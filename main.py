import os

from dotenv import load_dotenv
from pydantic_ai import Agent
from pydantic_ai.models.google import GoogleModel
from pydantic_ai.models.huggingface import HuggingFaceModel

from pydantic_ai.providers.google import GoogleProvider
from pydantic_ai.providers.huggingface import HuggingFaceProvider

import tools

load_dotenv()
#provider = GoogleProvider(api_key=os.getenv('GEMINI_API_KEY'))
#model = GoogleModel('gemini-2.5-pro', provider=provider)
#agent = Agent(model, 
#              system_prompt="You are an experienced programmer",
#              tools = [tools.read_file, tools.list_file, tools.rename_file])

def main():
    while True:
        #model_input = input("Which model do you want to use? \n")

        '''if model_input == "gemini":
            provider = GoogleProvider(api_key=os.getenv('GEMINI_API_KEY'))
            model = GoogleModel('gemini-2.5-pro', provider=provider)

        
        elif model_input == "qwen":'''
        provider = HuggingFaceProvider(api_key=os.getenv("HF_TOKEN"))
        model = HuggingFaceModel('deepseek-ai/DeepSeek-R1', provider = provider)
        
        agent = Agent(model, 
              system_prompt="You are an experienced programmer",
              tools = [tools.read_file, tools.list_file, tools.rename_file])

        user_input = input("what would you like me to do? \n")
            
        resp = agent.run_sync(user_input)
        print(resp.output)

if __name__ == "__main__":
    main()