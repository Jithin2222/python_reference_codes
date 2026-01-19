

# serialization (pickle) and deserialization (unpickle)

import pickle


users_info = {
    'name' : 'jithin',
    'age' : 21,
    'place' : 'Trivandrum'
}

# serialize to a file
with open("users_details.pkl","wb") as file:
    pickle.dump(users_info, file)

# serialize to a byte string
data_bytes = pickle.dumps(users_info)
print(users_info)
print(data_bytes)

with open("users_details.pkl","rb") as file:
    loaded_data = pickle.load(file)
print(loaded_data)

data_loaded_bytes = pickle.loads(data_bytes)


# try using json model in serialization

