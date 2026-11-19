
import math

def main():
    running=True
    while running:
        print("\n aerospace flight dynamics calculator\n1. Flight kinematics\n2. Projectile motion\n3. aerodynamic calculations\n4. Compare flight calculations\n5. Exit")
        choice=str.lstrip(input("Please select a number: "))
        if choice=="1" or choice=="Flight kinematics":
            flight_Kinematics()
        elif choice=="2" or choice=="Projectile motion":
            projectile_Motion()
        elif choice=="3" or choice=="Aerodynamic calculations":
            print("PLACEHOLDER2")
        elif choice=="4" or choice=="Compare flight calculations":
            print("PLACEHOLDER3")
        elif choice=="5" or choice=="Exit":
            print("Thanks for using the calculator")
            running=False
        else:
            print("Invalid option, please try again")

def flight_Kinematics():
    print("\nFlight kinematics selected")
    print("\n1. Initial velocity (u)\n2. Final velocity (v)\n3. Acceleration (a)\n4. Time (t)\n5. Displacement (s)")
    valid_variables={}
    running=True
    while running:
        choice=str.lower(input("Please select known a variable: "))
        if choice=="1" or choice=="u":
            variable="u"
        elif choice=="2" or choice=="v":
            variable="v"
        elif choice=="3" or choice=="a":
            variable="a"
        elif choice=="4" or choice=="t":
            variable="t"
        elif choice=="5" or choice=="s":
            variable="s"
        else:
            print("Invalid option, please try again")
            continue

        if variable in valid_variables:
            print("Variable already selected")
        else:
            while True:
                try:
                    value=float(input("Enter the value: "))
                    break
                except ValueError:
                    print("Invalid input, please enter a number")
            valid_variables[variable]=value

        if len(valid_variables)==3:
            running=False

    print("\nKnown variables:", valid_variables)
    print("\nCalculating missing variables...")

    if "u" in valid_variables and "a" in valid_variables and "t" in valid_variables:
        u=valid_variables["u"]
        a=valid_variables["a"]
        t=valid_variables["t"]
        v=u+(a*t)
        s=(u*t)+(0.5*a*t**2)
        print("\nRESULTS")
        print("Final velocity:", v, "m/s")
        print("Displacement:", s, "m")

    elif "u" in valid_variables and "v" in valid_variables and "t" in valid_variables:
        u=valid_variables["u"]
        v=valid_variables["v"]
        t=valid_variables["t"]
        if t != 0:
            a=(v-u)/t
            s=((u+v)/2)*t
            print("\nRESULTS")
            print("Acceleration:", a, "m/s^2")
            print("Displacement:", s, "m")
        else:
            print("Time cannot be zero")

    elif "u" in valid_variables and "v" in valid_variables and "a" in valid_variables:
        u=valid_variables["u"]
        v=valid_variables["v"]
        a=valid_variables["a"]
        if a != 0:
            t=(v-u)/a
            s=((u+v)/2)*t
            print("\nRESULTS")
            print("Time:", t, "seconds")
            print("Displacement:", s, "m")
        else:
            print("Acceleration cannot be zero for this calculation")

    elif "u" in valid_variables and "v" in valid_variables and "s" in valid_variables:
        u=valid_variables["u"]
        v=valid_variables["v"]
        s=valid_variables["s"]
        if u+v != 0:
            a=(v**2-u**2)/(2*s) if s != 0 else None
            t=(2*s)/(u+v)
            if a is not None:
                print("\nRESULTS")
                print("Acceleration:", a, "m/s^2")
                print("Time:", t, "seconds")
            else:
                print("Displacement cannot be zero for this calculation")
        else:
            print("Initial and final velocity cannot add up to zero for this calculation")

    elif "v" in valid_variables and "a" in valid_variables and "t" in valid_variables:
        v=valid_variables["v"]
        a=valid_variables["a"]
        t=valid_variables["t"]
        u=v-(a*t)
        s=(v*t)-(0.5*a*t**2)
        print("\nRESULTS")
        print("Initial velocity:", u, "m/s")
        print("Displacement:", s, "m")

    elif "v" in valid_variables and "t" in valid_variables and "s" in valid_variables:
        v=valid_variables["v"]
        t=valid_variables["t"]
        s=valid_variables["s"]
        if t != 0:
            u=(2*s/t)-v
            a=(v-u)/t
            print("\nRESULTS")
            print("Initial velocity:", u, "m/s")
            print("Acceleration:", a, "m/s^2")
        else:
            print("Time cannot be zero")

    elif "a" in valid_variables and "t" in valid_variables and "s" in valid_variables:
        a=valid_variables["a"]
        t=valid_variables["t"]
        s=valid_variables["s"]
        if t != 0:
            u=(s-(0.5*a*t**2))/t
            v=u+(a*t)
            print("\nRESULTS")
            print("Initial velocity:", u, "m/s")
            print("Final velocity:", v, "m/s")
        else:
            print("Time cannot be zero")

    elif "u" in valid_variables and "t" in valid_variables and "s" in valid_variables:
        u=valid_variables["u"]
        t=valid_variables["t"]
        s=valid_variables["s"]
        if t != 0:
            a=(2*(s-(u*t)))/(t**2)
            v=u+(a*t)
            print("\nRESULTS")
            print("Acceleration:", a, "m/s^2")
            print("Final velocity:", v, "m/s")
        else:
            print("Time cannot be zero")

    elif "u" in valid_variables and "a" in valid_variables and "s" in valid_variables:
        u=valid_variables["u"]
        a=valid_variables["a"]
        s=valid_variables["s"]
        v_squared=u**2+(2*a*s)
        if v_squared >= 0 and a != 0:
            v=math.sqrt(v_squared)
            t=(v-u)/a
            print("\nRESULTS")
            print("Final velocity:", v, "m/s")
            print("Time:", t, "seconds")
        else:
            print("No valid real solution for these values")

    elif "v" in valid_variables and "a" in valid_variables and "s" in valid_variables:
        v=valid_variables["v"]
        a=valid_variables["a"]
        s=valid_variables["s"]
        u_squared=v**2-(2*a*s)
        if u_squared >= 0 and a != 0:
            u=math.sqrt(u_squared)
            t=(v-u)/a
            print("\nRESULTS")
            print("Initial velocity:", u, "m/s")
            print("Time:", t, "seconds")
        else:
            print("No valid real solution for these values")
    else:
        print("This combination is not currently supported")
def projectile_Motion():
    print("\nProjectile motion selected\n1. Initial velocity (u)\n2. Launch angle (theta)\n3. Flight time (T)\n4. Maximum height (H)\n5. Horizontal range (s)")
    valid_variables={}
    running=True
    while running:
        choice=str.lower(input("Please seclect a known variable"))
        if choice=="1" or choice=="u":
            variable="u"
        elif choice=="2" or choice=="theta" or choice=="θ" or choice=="Θ":
            variable="theta"
        elif choice=="3" or choice=="t":
            variable="T"
        elif choice=="4" or choice=="h":
            variable="H"
        elif choice=="5" or choice=="s":
            variable="S"
        else:
            print("Invalid option, please try again")
            continue
        if variable in valid_variables:
            print("Variable already selected")
        else:
            while True:
                try:
                    value=float(input("Enter the value: "))
                    break
                except ValueError:
                    print("Invalid input, please enter a number")
            valid_variables[variable]=value

        if len(valid_variables)==2:
            running=False

    print("\nKnown variables:", valid_variables)
main()
