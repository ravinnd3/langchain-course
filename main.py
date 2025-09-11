import os
from langchain_core .prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import OllamaLLM
from dotenv import load_dotenv

# from openai import OpenAI
# from langsmith import traceable
# from langsmith.wrappers import wrap_openai

# from langchain_community.chat_models import ChatOpenAI

load_dotenv()  # take environment variables from .env.


def main():
    print("Hello from langchain-course!")
    # client = OpenAI(api_key=os.getenv("OPEN_API_KEY"))
    # openai_client = wrap_openai(client)

    information = """Swami Vivekananda 
    (12 January 1863 4 July 1902), born Narendranath Datta[b], was an Indian Hindu monk,
      philosopher, author, religious teacher, and the chief disciple of the Indian mystic 
      Ramakrishna.[4][5] Vivekananda was a major figure in the introduction of Vedanta and Yoga
        to the Western world, and is credited with raising interfaith awareness and 
        elevating Hinduism to the status of a major world religion.

Born into an aristocratic Bengali Kayastha family in Calcutta (now Kolkata), 
Vivekananda showed an early inclination towards religion and spirituality. At the age of 18, 
he met Ramakrishna and became his devoted disciple, and later took up the vows of a sannyasin 
(renunciate). Following Ramakrishna’s death, Vivekananda travelled extensively across the I
ndian subcontinent as a wandering monk, gaining first-hand knowledge of the often harsh living 
conditions endured by the Indian masses under then British India, he sought a way to alleviate 
their suffering by establishing social services but lacked capital. In 1893, he travelled to 
the United States to participate in the Parliament of the World's Religions in Chicago, where 
he delivered a landmark speech beginning with the words "Sisters and brothers of America...". 
His powerful message introduced Hindu spiritual thought and advocated for both religious 
tolerance and universal acceptance.[10][11] The speech made a profound impression; an American 
newspaper described him as "an orator by divine right and undoubtedly the greatest figure at 
the Parliament"""

    summary_template = """Summarize the following {information} in a concise manner:
    1. summarize in 5 points
    2. each point should be less than 20 words"""

    summary_prompt_template = PromptTemplate(
    input_variables=["information"],
    template=summary_template)

    # This is for Open AI
    llm = ChatOpenAI(temperature=1,model="gpt-5", openai_api_key=os.getenv("OPEN_API_KEY"))

    # llm = OpenAI(os.getenv("OPEN_API_KEY"))
    # openai_client = wrap_openai(llm)
    # This is for Ollama
    # llm = OllamaLLM(model="gemma3:270m", temperature=1)
    chain = summary_prompt_template | llm

    # @traceable
    # def invoke_chain(chain, input):
    #     return chain.invoke(input)
    
    # response = invoke_chain(chain, {"information": information})
    # print(response.content) 
    response = chain.invoke({"information": information})
    print(response)


if __name__ == "__main__":
    main()
