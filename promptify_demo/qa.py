from promptify import OpenAI
from promptify_builder import PromptifyBuilder
from dotenv import load_dotenv
import os

load_dotenv()


def runQaAgent(context: str, question: str, domain: str):
    api_key = os.getenv("OPENAI_API_KEY")
    model = OpenAI(api_key)

    builder = PromptifyBuilder(model)
    result = builder.setTemplate("ner.jinja").setContext(
        context).addParameter("domain", domain).addParameter("labels", None).build()
    # print(result["text"])


if __name__ == "__main__":
    context = """
        The patient is a 93-year-old female with a medical  				 
        history of chronic right hip pain, osteoporosis,					
        hypertension, depression, and chronic atrial						
        fibrillation admitted for evaluation and management				
        of severe nausea and vomiting and urinary tract				
        infectionill fell agonisingly short of his half-century, dismissed for 47 by Faheem Ashraf in the 10th over. The dismissal came immediately after a lengthy break, during which Gill required medical attention for cramps.
    """

    question = "In how many balls Abhishek reached his half century"
    domain = "medical"
    runQaAgent(context, question, domain)
