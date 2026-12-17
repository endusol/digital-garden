from digital_garden.contract import get_contract
from digital_garden.contract.contract_rule_1 import ContractRule1


# request = [1, 2, 'all-tags-format']
# subset = get_contract(request)
# for name in subset:
#     print(name)

CR_v1 = list(get_contract([1]).values())[0]
CR_v2 = ContractRule1
print(CR_v1)
print(CR_v2)
print(CR_v1 is CR_v2)
CR_v1.name = 'spam'
print(CR_v2.name)
