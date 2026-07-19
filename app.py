from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from pydantic import BaseModel
from typing import Optional,List
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

load_dotenv()

model = ChatMistralAI(model = "mistral-medium-latest")

class Movie(BaseModel):
     title : str
     release_year : Optional[int]
     genre : List[str]
     director : Optional[str]
     cast : Optional[str]
     rating : Optional[float]
     summary : str

parser = PydanticOutputParser(pydantic_object=Movie)

prompt = ChatPromptTemplate.from_messages([
     ("system", """
     Extract movie information from the paragraph
     {format_instructions}"""),
     ("human","{paragraph}")
])

para = input("Paste the Paragraph : ")

chain = prompt | model | parser

movie_data = chain.invoke({
     "paragraph": para,
     "format_instructions": parser.get_format_instructions()
})


print(movie_data)