from groq import Groq

client=Groq(api_key="")
response=client.chat.completions.create(model="qwen/qwen3.8-27b",messages=[
{
"role":"user",
"content":"Classify this review as Positive or Negative: These are one examples : Review : The services was awesome Sentiment : Positive as they were happy" " 'The product is very bad and doesnt work at all !!!!'"
}

],temperature=0)

print(response.choices[0].message.content)

