def key_value_swap(dictionary):
  """
  ## add to this as well as doctests

  >>> key_value_swap({'a': 1, 'b': 3, 'c': 4})
  {1: 'a', 3: 'b', 4: 'c'}
  >>> key_value_swap({'a': 1, 3: 'b', 'c': 4})
  {1: 'a', 'b': 3, 4: 'c'}
  >>> key_value_swap({'a': 1, 'b': 1, 'c': 4})
  {1: ['a','b'], 4: 'c'}
  ## keys cannot be identical (but values can) so when we swap in this case we'll have to be extra careful
  """

new_dict={}
for key in dictionary:
  value=dictionary[key]

if value in new_dict:
  if type(new_dict[value])==list:
    new_dict[value].append(key)
  else:
    new_dict[value]=[new_dict[value],key]
else:
  new_dict[value]=key

return new_dict

