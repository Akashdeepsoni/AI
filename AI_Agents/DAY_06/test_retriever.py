from retriever import retrieve

filename, content = retrieve("weather")
print(filename)
print()
print(content)