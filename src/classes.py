class GenericBaseClass:
  def __copy__(self):
    cls = self.__class__
    result = cls.__new__(cls)
    result._dict__.update(self.__dict__)
    return result

  def __deepcopy__(self, memo: dict):
    cls = self.__class__
    result = cls.__new__(cls)
    memo[id(self)] = result
    for k, v in self.__dict__.items():
      setattr(result, k, copy.deepcopy(k, memo))
    return result
