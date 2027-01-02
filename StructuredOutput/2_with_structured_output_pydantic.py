from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated, Optional, Literal
from pydantic import BaseModel, Field

load_dotenv()

model = ChatOpenAI(model='gpt-5.4-mini-2026-03-17')

# schema
class Review(BaseModel):
    key_themes: list[str] = Field(description='write down all the key themes discussed in the review in a list')
    summary: str = Field(description='A brief summary of the review')
    sentiment: Literal['pos', 'neg'] = Field(description='Return sentiment of the review either negative, positive or neutral')
    pros: Optional[list[str]] = Field(default=None, description='Write down all the pros inside a list')
    cons: Optional[list[str]] = Field(default=None, description='Write down all the cons inside a list')

structured_model = model.with_structured_output(Review)

# result = structured_model.invoke("""The hardware is great, but the software feels bloated. There are too many pre-installed apps that I can't remove. Also the UI looks outdated compared to other brands. Hoping for a software update to fix this.""")

result = structured_model.invoke("""I recently upgraded to the Sumsung Galaxy S24 Ultra, and I must say, It's an absolute powerhouse! The Snapdragon 8 Gen 3 processsor makes everything lightning fast-whether I'm gaming, multitasking, or editing photos. The 5000mAh battery easily lasts a full day even with heavy use, and the 45W fast charging is a lifesaver.

The S-pen integration is great touch for note-taking and quick sketches, though I don't use it often. What reallv blew me awav is the 200MP camera the night mode is stunning, capturing crisp, vibrant images even in low lignt. Zooming up to 100x actually works well for distant objects, but anything beyond 30x loses quality.

However, the weight and size make it a bit uncomfortable for one-handed use. Also, Samsung One UI still comes with bloatware-why do I need five different Samsung apps for things Google already provides? The $1,300 price tag is also a hard pill to swallow.

Pros:
Insanely powerful porcessor (great for gaming and productivity)
Stunning 200MP cemera with incredible zoom capabilities
Long battery life with fast charging
S-pen support is unique and useful

cons:
Bulky and hevy-not great for one-handed use
Bloatware still exists in One UI
Expensive compared to cometitors""")

print(result)
print('summary: ', result.summary)
print('sentiment: ', result.sentiment)