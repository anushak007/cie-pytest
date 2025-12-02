from vehi import vehi_details
def test_pro_details():
    expected_output=(
        "Vehicle number       :  1\n" 
        "Vehicle owner        :  ABC\n"
        "Vehicle Type         :  car\n"
        "Year of Manufacture  :  2002"
    )

    assert vehi_details(1,"ABC","car",2002)==expected_output