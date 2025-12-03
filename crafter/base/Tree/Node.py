"""
Module defining a basic tree node structure.
"""
class Node:
    def __init__(self):
        self.__parent = None
        self.__children = {}

    def add_child(self, key, node):
        if isinstance(node, Node) and node is not self and key not in self.__children:
            self.__children[key] = node
            node.__parent = self

    def get_children(self):
        return self.__children
    
    def is_leaf(self):
        return len(self.__children) == 0
    
    def is_root(self):
        return self.__parent is None
    
    def call(self, func, *args, **kwargs):
        for child in self.__children.values():
            if(hasattr(child, func)):
                child.call(func, *args, **kwargs)
        if hasattr(self, func):
            getattr(self, func)(*args, **kwargs)