## bad file due to inadvertant save


print("Result for current directory:")
output = get_files_info("calculator", ".")
print(output)
#print(get_files_info("calculator", "."))
from functions.get_files_info import get_files_info


#print(get_files_info("calculator", "/bin"))
print("Result for 'pkg' directory:")
output = get_files_info("calculator", "pkg")
print(output)

#print(get_files_info("calculator", "/bin"))
print("Result for '/bin' directory:")
output = get_files_info("calculator", "/bin")
print(output)

#print(get_files_info("calculator", "../"))
print("Result for '../' directory:")
output = get_files_info("calculator", "../")
print(output)   

