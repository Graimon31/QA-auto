#from collections.abc import Iterable

#objects = [10, "hello", [1, 2, 3]]
#result = (i for i in range(len(objects)) try iter(objects) return True except TypeError: return False)
#result = (x for x in objects if isinstance(x, Iterable))
#print(list(result))


#Способ с try, except

objects = [10, "hello", [1, 2, 3]]
def if_iterable(objects):
    for i in objects:
        try:
            iter(i)
            yield True
        except TypeError:
            yield False
print(list(if_iterable(objects)))