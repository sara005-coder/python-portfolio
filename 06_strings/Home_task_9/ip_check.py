#ip_check.py
def is_valid_part(part):
        """ check if part of address digit and in the scopem 255 and return true or false """
        if part.isdecimal and int(part)<=255:
            return True
        else:
            return False

def ip_problem(address):
        """ check if the ip have 3 dots and check the part of  based on the split and check if it same conditional or not """
        if address.count('.')!=3:
            return f"invalid : it need exactly 3 dots"
       
        for part in  address.split('.'):
             if part =="":
                  return " invalid : apart is empety "  
             elif  not is_valid_part(part):
                  return f" invalid : {part} is not a number from 0 to 255"
        return ""

def main():
       """ ask the ip address with strip and check if the proplem empty or not """
       address = input("IPv4 address: ").strip()
       problem = ip_problem(address)

       if problem == "":
        print(f"{address} is valid.")
       else:
        print(f"Invalid\n: {problem}")
main()



                

        