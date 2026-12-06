'''
Comments, Escape Sequences & Print Statement

Comments
  . Comments are used to explain code and are ignored by the Python interpreter.
  . Single-line comments start with #.
  . Multi-line comments are enclosed in \''' or \"""
'''
  # e,g., # This is a single-line comment


'''
This is a
multi-line comment
'''

'''

Escape Sequences

 . Escape sequences are used to include special characters in strings.
 . Common escape sequences:
     . \n: Newline
     . \t: Tab
     . \\: Backslash
     . \": Double quote
     . \': Single quote

. Example:
'''
print("Hello\nWorld!")
print("This is a tab\tcharacter.")

'''
Print Statement
        . The print() function is used to display output.
        . You can use sep and end parameters to customize the output
'''

# Comments, Escape Sequences & Print Statement:


print("Hello\nWorld") # (\n:Newline)

print("This is a tab\tcharacter.") # (\t:Tab)

print('Hello World',"Harry",5,sep="/")  # At the end of str (/) customize the output.

print("Hello" , "World", end="!\n") # At the end of Line (!) customize the output.

print("Hello", "World", sep=", ", end="!\n")