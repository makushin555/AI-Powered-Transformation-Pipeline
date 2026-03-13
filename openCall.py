import os
from dotenv import load_dotenv
import openai
import pandas as pd
import numpy as np 
from pydantic import BaseModel, Field
from typing import Optional, List, Union, Literal
from enum import Enum
import json
from schema import PropertyData


# Load environment variables from .env file
load_dotenv()

# Retrieve API keys from environment variables
openai_api_key = os.environ.get("OPENAI_API_KEY")

# If you want to hardcode the key (not recommended), uncomment the line below
# openai_api_key = "sk-proj-..."

# Initialize the OpenAI client
# openai.api_key = openai_api_key
client = openai.OpenAI(api_key=openai_api_key)

# Specify the model
model = "gpt-4o"




# print(df.head())
# print(df.iloc[0])

def ensure_list(x):
    if isinstance(x, str):
        try:
            return json.loads(x)
        except json.JSONDecodeError:
            pass
    return x



def extract_property_data(df, row):
    df["attr"] = df["attr"].apply(ensure_list)
    # 3. Grab the very first row as a dict
    first_row = df.iloc[row]            # zero‑based; change index for a different row
    record: dict = first_row.to_dict()

    # 4. Convert that dict to a JSON string
    #    default=str ensures dates and other non‑serializable types become strings
    json_data: str = json.dumps(record, default=str, ensure_ascii=False)

    # 5. Build your prompt (still a plain Python str)
    prompt: str = (json_data)
    return prompt
# # 6. (Optional) sanity check
# assert isinstance(prompt, str)
# print(prompt)

# print(type(prompt))  # should be <class 'str'>

def call_openai_api(prompt: str, schema_json):
    """
    Calls the OpenAI Chat Completion API with Structured Outputs.
    """
    response = client.chat.completions.parse(
        model="gpt-4o-2024-08-06",   # must use a model supporting json_schema
        response_format= schema_json,
        # {
        #     "type": "json_schema",
        #     "json_schema": schema_json,
        #     "strict": True           
        # },
        messages=[
            {"role": "system", "content": "You are an expert real‑estate analyst."},
            {"role": "user",   "content": prompt}
        ],
        max_tokens=5000,
        temperature=0.1,
    )
    return response.choices[0].message.content

# response = client.chat.completions.create(
#     model="gpt-4o-2024-08-06",
#     response_format={
#         "type": "json_schema",
#         "json_schema": {
#             # Optional: name your schema
#             "name": "PropertyData",

#             # Enforce that the model’s output exactly matches the schema
#             "strict": True,

#             # Put your Pydantic schema dict here
#             "schema": schema_json
#         }
#     },
#     messages=[
#         {"role": "system", "content": "You are an expert real‑estate analyst."},
#         {"role": "user",   "content": prompt}
#     ],
#     max_tokens=500,
#     temperature=0.2,
# )


def call_openai_resp(prompt: str, schema_json):
    response = client.responses.parse(
        model="gpt-4o-2024-08-06",
        temperature=0.1,
        input=[
            {
                "role": "system",
                "content": (
                    "You are an Extraction Specialist whose sole responsibility "
                    "is to transform raw listing records into a well-formed JSON "
                    "object conforming to our target schema."
                ),
            },
            {"role": "user", "content": prompt},
        ],
        text_format=schema_json
    )
    return response.output_parsed







if __name__ == "__main__":
    schema_json = PropertyData
    # .model_json_schema() 
    # 1. Load your sheet
    df = pd.read_excel('/Users/alexandermakushin/Desktop/OPENAI_PP/combined_proposals.xlsx')
    df = df.where(pd.notnull(df), None)    # turn NaN → None
    row = 100 # specify the row index you want to process
    
    prompt = extract_property_data(df, row)
    print("Prompt:", prompt)
    print(type(prompt))  # should be <class 'str'>
    # 7. Call the OpenAI API
    response_content = call_openai_api(prompt, schema_json)
    response_content2 = call_openai_resp(prompt, schema_json)
    
    # 8. Print the response
    print("Response:", response_content)
    print("Response2:", response_content2)

    
    
# from pprint import pprint

# # Convert to dict
# data_dict = property_data.model_dump(mode='json')  # For Pydantic v2; use `.dict()` for v1

# # Pretty print
# pprint(data_dict)
