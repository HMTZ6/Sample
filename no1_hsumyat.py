

ra=(input("Enter the radius number"))

choice=input(" Press'1' to find diameter, '2' to find area, '3' to find circimfrence" )

if choice=="1":
    print("The diameter of circle is  "+str(ra+ra))
elif choice=="2":
    print("The area of circle is  "+(3*ra*ra))
elif choice=="3":
    print("The circumfrence of circle is  "+(2*ra))
