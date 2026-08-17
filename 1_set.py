my_set = {'elad', 23, 'apple', '09-12-2002',  False}
print(my_set)
words = ['Alice', 'Bob', 'Alice', 'Charlie', 'Bob', 'David', 'Alice']
print(words)
words_set = (set(words))
print(words_set)
print('how much different words?',len(words_set))
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(numbers)
numbers_set = set(numbers)
print(numbers_set)
print(len(numbers_set) == len(numbers))
sci_fi_movies = {'The Matrix', 'Inception', 'Interstellar', 'Blade runner 2049'}
print(sci_fi_movies)
thriller_movies = {'inception', 'Shutter island', 'The Matrix', 'Memento'}
print(thriller_movies)
sci_fi_movies.update(thriller_movies)
print('new set', sci_fi_movies)
