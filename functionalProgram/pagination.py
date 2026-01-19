#1. Simple pagination

# def paginate(items, page_size=10):

#     for i in range(0, len(items), page_size):
#         yield items[i:i + page_size]

# data = list(range(1, 101))  # Data from 1 to 100

# paginator = paginate(data, page_size=10)

# for page_num, page_data in enumerate(paginator, 1):
#     print(f"Page {page_num}: {page_data}")


# using without generator :

def get_all_pages():
    all_pages = []
    for i in range(1000):
        all_pages.append(f"Page {i} data")
    return all_pages  # Memory overload! 📈

pages = get_all_pages()  # Loads 1000 pages into memory!


# using generator:

def get_pages_one_by_one():
    for i in range(1000):
        yield f"Page {i} data"  # Give one page, then pause

page_generator = get_pages_one_by_one()
page1 = next(page_generator)  # Only "Page 1 data" in memory
page2 = next(page_generator)  # Only "Page 2 data" in memory  
# Memory efficient! 📉

''''
🎮 Generator = Video Game Checkpoints
Think of a generator like video game checkpoints:

Normal function: Play entire game in one sitting (exhausting!)

Generator function: Play level 1 → Save → Play level 2 → Save → etc.
'''