
def vehi_details(v_no,v_owner,v_type,yom):
    result=(
        f"Vehicle number       :  {v_no}\n" 
        f"Vehicle owner        :  {v_owner}\n"
        f"Vehicle Type         :  {v_type}\n"
        f"Year of Manufacture  :  {yom}"
    )
    return result
if __name__=="__main__":
    v_no = 1
    v_owner = "ABC" 
    v_type = "car"
    yom = 2002
    print(vehi_details(v_no,v_owner,v_type,yom))