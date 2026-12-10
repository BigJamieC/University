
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
            aerodynamic_Calculations()
        elif choice=="4" or choice=="Compare flight calculations":
            compare_Flight_Calculations()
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
        choice=str.lower(input("Please select a variable: "))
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
    print("\nProjectile motion selected")
    print("\n1. Initial velocity (u)\n2. Launch angle (theta)\n3. Flight time (T)\n4. Maximum height (H)\n5. Horizontal range (s)")
    valid_variables={}
    running=True
    while running:
        choice=str.lower(input("Please select a known variable: "))
        if choice=="1" or choice=="u":
            variable="u"
        elif choice=="2" or choice=="theta" or choice=="θ":
            variable="theta"
        elif choice=="3" or choice=="t":
            variable="T"
        elif choice=="4" or choice=="h":
            variable="H"
        elif choice=="5" or choice=="s":
            variable="s"
        else:
            print("Invalid option, please choose an appropriate option")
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
    print("\nCalculating missing variables...")

    g=9.81

    if "u" in valid_variables and "theta" in valid_variables:
        u=valid_variables["u"]
        theta=math.radians(valid_variables["theta"])

        T=(2*u*math.sin(theta))/g
        H=(u**2*(math.sin(theta)**2))/(2*g)
        s=(u**2*math.sin(2*theta))/g

        print("\nRESULTS")
        print("Flight time:", T, "seconds")
        print("Maximum height:", H, "m")
        print("Horizontal range:", s, "m")

    elif "u" in valid_variables and "T" in valid_variables:
        u=valid_variables["u"]
        T=valid_variables["T"]

        if u>0 and T>0 and (g*T)/(2*u)<=1:
            theta=math.asin((g*T)/(2*u))
            H=(g*T**2)/8
            s=u*math.cos(theta)*T

            print("\nRESULTS")
            print("Launch angle:", math.degrees(theta), "degrees")
            print("Maximum height:", H, "m")
            print("Horizontal range:", s, "m")
        else:
            print("No valid solution for these values")

    elif "u" in valid_variables and "H" in valid_variables:
        u=valid_variables["u"]
        H=valid_variables["H"]

        if u>0 and H>=0 and (2*g*H)/(u**2)<=1:
            theta=math.asin(math.sqrt((2*g*H)/(u**2)))
            T=(2*u*math.sin(theta))/g
            s=(u**2*math.sin(2*theta))/g

            print("\nRESULTS")
            print("Launch angle:", math.degrees(theta), "degrees")
            print("Flight time:", T, "seconds")
            print("Horizontal range:", s, "m")
        else:
            print("No valid solution for these values")

    elif "u" in valid_variables and "s" in valid_variables:
        u=valid_variables["u"]
        s=valid_variables["s"]

        if u>0 and s>=0 and (g*s)/(u**2)<=1:
            theta1=0.5*math.asin((g*s)/(u**2))
            theta2=(math.pi/2)-theta1

            T1=(2*u*math.sin(theta1))/g
            H1=(u**2*(math.sin(theta1)**2))/(2*g)

            print("\nSOLUTION 1")
            print("Launch angle:", math.degrees(theta1), "degrees")
            print("Flight time:", T1, "seconds")
            print("Maximum height:", H1, "m")

            if theta1!=theta2:
                T2=(2*u*math.sin(theta2))/g
                H2=(u**2*(math.sin(theta2)**2))/(2*g)

                print("\nSOLUTION 2")
                print("Launch angle:", math.degrees(theta2), "degrees")
                print("Flight time:", T2, "seconds")
                print("Maximum height:", H2, "m")
        else:
            print("No valid solution for these values")

    elif "theta" in valid_variables and "T" in valid_variables:
        theta=math.radians(valid_variables["theta"])
        T=valid_variables["T"]

        if 0<theta<=math.pi/2 and T>0:
            u=(g*T)/(2*math.sin(theta))
            H=(g*T**2)/8
            s=u*math.cos(theta)*T

            print("\nRESULTS")
            print("Initial velocity:", u, "m/s")
            print("Maximum height:", H, "m")
            print("Horizontal range:", s, "m")
        else:
            print("No valid solution for these values")

    elif "theta" in valid_variables and "H" in valid_variables:
        theta=math.radians(valid_variables["theta"])
        H=valid_variables["H"]

        if 0<theta<=math.pi/2 and H>0:
            u=math.sqrt((2*g*H)/(math.sin(theta)**2))
            T=(2*u*math.sin(theta))/g
            s=(u**2*math.sin(2*theta))/g

            print("\nRESULTS")
            print("Initial velocity:", u, "m/s")
            print("Flight time:", T, "seconds")
            print("Horizontal range:", s, "m")
        else:
            print("No valid solution for these values")

    elif "theta" in valid_variables and "s" in valid_variables:
        theta=math.radians(valid_variables["theta"])
        s=valid_variables["s"]

        if 0<theta<math.pi/2 and s>0:
            u=math.sqrt((g*s)/math.sin(2*theta))
            T=(2*u*math.sin(theta))/g
            H=(u**2*(math.sin(theta)**2))/(2*g)

            print("\nRESULTS")
            print("Initial velocity:", u, "m/s")
            print("Flight time:", T, "seconds")
            print("Maximum height:", H, "m")
        else:
            print("No valid solution for these values")

    elif "T" in valid_variables and "H" in valid_variables:
        T=valid_variables["T"]
        H=valid_variables["H"]

        if T>0 and H>=0:
            expected_H=(g*T**2)/8

            if abs(H-expected_H)<0.000001:
                print("Flight time and maximum height are consistent")
                print("Initial velocity and launch angle cannot be uniquely calculated")
                print("Horizontal range cannot be uniquely calculated")
            else:
                print("These values are not consistent with projectile motion")
        else:
            print("No valid solution for these values")

    elif "T" in valid_variables and "s" in valid_variables:
        T=valid_variables["T"]
        s=valid_variables["s"]

        if T>0 and s>=0:
            horizontal_velocity=s/T
            vertical_velocity=(g*T)/2

            u=math.sqrt(horizontal_velocity**2+vertical_velocity**2)
            theta=math.degrees(math.atan2(vertical_velocity,horizontal_velocity))
            H=(g*T**2)/8

            print("\nRESULTS")
            print("Initial velocity:", u, "m/s")
            print("Launch angle:", theta, "degrees")
            print("Maximum height:", H, "m")
        else:
            print("No valid solution for these values")

    elif "H" in valid_variables and "s" in valid_variables:
        H=valid_variables["H"]
        s=valid_variables["s"]

        if H>0 and s>=0:
            theta=math.atan2(4*H,s)
            u=math.sqrt((2*g*H)/(math.sin(theta)**2))
            T=(2*u*math.sin(theta))/g

            print("\nRESULTS")
            print("Initial velocity:", u, "m/s")
            print("Launch angle:", math.degrees(theta), "degrees")
            print("Flight time:", T, "seconds")
        else:
            print("No valid solution for these values")


def aerodynamic_Calculations():
    print("\nAerodynamic calculations selected")
    print("1. Air density")
    print("2. Dynamic pressure")
    print("3. Lift force")
    print("4. Drag force")
    print("5. Drag coefficient calculator")

    choice=input("Please select a calculation: ")

    if choice=="1":
        print("\nAir density calculation")

        while True:
            try:
                pressure=float(input("Enter air pressure (kPa): "))
                temperature=float(input("Enter air temperature (C): "))

                if pressure>0 and temperature>-273.15:
                    break
                else:
                    print("Values must be physically valid")
            except ValueError:
                print("Invalid input, please enter a number")

        R=287
        temperature=temperature+273.15
        density=(pressure*1000)/(R*temperature)

        print("\nRESULTS")
        print("Air density:", density, "kg/m^3")

    elif choice=="2":
        print("\nDynamic pressure calculation")

        while True:
            try:
                density=float(input("Enter air density (kg/m^3): "))
                velocity=float(input("Enter velocity (m/s): "))

                if density>0 and velocity>=0:
                    break
                else:
                    print("Density must be positive and velocity cannot be negative")
            except ValueError:
                print("Invalid input, please enter a number")

        dynamic_pressure=0.5*density*velocity**2

        print("\nRESULTS")
        print("Dynamic pressure:", dynamic_pressure, "Pa")

    elif choice=="3":
        print("\nLift force calculation")

        while True:
            try:
                density=float(input("Enter air density (kg/m^3): "))
                velocity=float(input("Enter velocity (m/s): "))
                area=float(input("Enter wing area (m^2): "))
                lift_coefficient=float(input("Enter lift coefficient: "))

                if density>0 and velocity>=0 and area>0 and lift_coefficient>=0:
                    break
                else:
                    print("Please enter physically valid values")
            except ValueError:
                print("Invalid input, please enter a number")

        dynamic_pressure=0.5*density*velocity**2
        lift=dynamic_pressure*area*lift_coefficient

        print("\nRESULTS")
        print("Dynamic pressure:", dynamic_pressure, "Pa")
        print("Lift force:", lift, "N")

    elif choice=="4":
        print("\nDrag force calculation")

        while True:
            try:
                density=float(input("Enter air density (kg/m^3): "))
                velocity=float(input("Enter velocity (m/s): "))
                area=float(input("Enter wing area (m^2): "))
                drag_coefficient=float(input("Enter drag coefficient: "))

                if density>0 and velocity>=0 and area>0 and drag_coefficient>=0:
                    break
                else:
                    print("Please enter physically valid values")
            except ValueError:
                print("Invalid input, please enter a number")

        dynamic_pressure=0.5*density*velocity**2
        drag=dynamic_pressure*area*drag_coefficient

        print("\nRESULTS")
        print("Dynamic pressure:", dynamic_pressure, "Pa")
        print("Drag force:", drag, "N")
        
    elif choice=="5":
        print("\nDrag coefficient calculation")

        while True:
            try:
                density=float(input("Enter air density (kg/m^3): "))
                velocity=float(input("Enter velocity (m/s): "))
                area=float(input("Enter wing area (m^2): "))
                drag=float(input("Enter drag force (N): "))

                if density>0 and velocity>0 and area>0 and drag>=0:
                    break
                else:
                    print("Please enter physically valid values")
            except ValueError:
                print("Invalid input, please enter a number")

        dynamic_pressure=0.5*density*velocity**2
        drag_coefficient=drag/(dynamic_pressure*area)

        print("\nRESULTS")
        print("Dynamic pressure:", dynamic_pressure, "Pa")
        print("Drag coefficient:", drag_coefficient)

    else:
        print("Invalid option, please try again")


def compare_Flight_Calculations():
    print("\nCompare flight calculations")

    flights={}

    for flight in ["Flight 1","Flight 2"]:
        print("\n", flight)

        while True:
            try:
                u=float(input("Enter initial velocity (m/s): "))
                theta=float(input("Enter launch angle (degrees): "))

                if u>0 and 0<theta<=90:
                    break
                else:
                    print("Velocity must be positive and angle must be between 0 and 90 degrees")
            except ValueError:
                print("Invalid input, please enter a number")

        theta=math.radians(theta)

        T=(2*u*math.sin(theta))/9.81
        H=(u**2*(math.sin(theta)**2))/(2*9.81)
        s=(u**2*math.sin(2*theta))/9.81

        flights[flight]={"u":u,"T":T,"H":H,"s":s}

    print("\nFLIGHT COMPARISON")

    for flight in flights:
        print("\n", flight)
        print("Initial velocity:", flights[flight]["u"], "m/s")
        print("Flight time:", flights[flight]["T"], "seconds")
        print("Maximum height:", flights[flight]["H"], "m")
        print("Horizontal range:", flights[flight]["s"], "m")

    print("\nCOMPARISON RESULTS")

    if flights["Flight 1"]["T"]>flights["Flight 2"]["T"]:
        print("Flight 1 has a longer flight time")
    elif flights["Flight 2"]["T"]>flights["Flight 1"]["T"]:
        print("Flight 2 has a longer flight time")
    else:
        print("Both flights have the same flight time")

    if flights["Flight 1"]["H"]>flights["Flight 2"]["H"]:
        print("Flight 1 reaches a greater maximum height")
    elif flights["Flight 2"]["H"]>flights["Flight 1"]["H"]:
        print("Flight 2 reaches a greater maximum height")
    else:
        print("Both flights reach the same maximum height")

    if flights["Flight 1"]["s"]>flights["Flight 2"]["s"]:
        print("Flight 1 has a greater horizontal range")
    elif flights["Flight 2"]["s"]>flights["Flight 1"]["s"]:
        print("Flight 2 has a greater horizontal range")
    else:
        print("Both flights have the same horizontal range")

main()
