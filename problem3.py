def is_permutation(string1, string2):
  """
  ## add to this and doctests

  >>> is_permutation("aaaa", "aaaa")
  True
  >>> is_permutation("aba", "aab")
  True
  >>> is_permutation("abc", "cbd")
  False
  """
dict1=string_to_char_dict(string1)
dict2=string_to_char_dict(string2)

if dict1==dict2:
  return True
else:
  return False
