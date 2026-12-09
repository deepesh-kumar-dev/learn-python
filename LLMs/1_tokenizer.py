import tiktoken

tokenizer = tiktoken.encoding_for_model(model_name="gpt-4")

user_query = "Hello there how are you?"
token_ids = tokenizer.encode(user_query)
print("token_ids:", token_ids)


decoded_token_ids_result = tokenizer.decode(token_ids)
print("decoded_token_ids_result:", decoded_token_ids_result)