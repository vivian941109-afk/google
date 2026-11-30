from google import genai

api_key = ""

client = genai.Client(api_key=api_key)

print("+----------------------------+")
print("+Gemini AI                   +")
print("+自由提問，打q，就離開        +")
print("+            健行資工李怡瑾  +")
print("+----------------------------+")
while True:
    I = input("B11413069 李怡瑾說：")
    if I == "q": break
    stream = client.models.generate_content_stream(
        model="gemini-2.5-flash",
        contents = I
    )

    for i in stream:
        print(i.text, end="", flush=True)
    print()