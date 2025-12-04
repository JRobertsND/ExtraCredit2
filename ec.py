import csv
from collections import defaultdict
import sys

def main():
    filename = "input.csv"
    args = sys.argv[1:]

    if args and not args[0].startswith("--"):
        filename = args[0]
        args = args[1:]

    V1 = []
    V2 = []
    E1 = []
    E2 = []
    R1 = defaultdict(list)
    R2 = defaultdict(list)
    S1 = ''
    S2 = ''

    with open(filename, 'r', newline='') as csvfile:
        csv_read = csv.reader(csvfile)

        for row in csv_read:
            if not row:
                continue
            elif row[0] == 'V1':
                V1.extend(row[1:])
            elif row[0] == 'V2':
                V2.extend(row[1:])
            elif row[0] == "E1":
                E1.extend(row[1:])
            elif row[0] == "E2":
                E2.extend(row[1:])
            elif row[0] == "R1":
                for rule in row[1:]:
                    key, value = rule.split(">")
                    R1[key].extend([value])
            elif row[0] == "R2":
                for rule in row[1:]:
                    key, value = rule.split(">")
                    R2[key].extend([value])
            elif row[0] == "S1":
                S1 = row[1]
            elif row[0] == "S2":
                S2 = row[1]

    if "--union" in args:
        V_new, E_new, R_new, S_new = union(V1, V2, E1, E2, R1, R2, S1, S2)
    elif "--concatenation" in args:
        V_new, E_new, R_new, S_new = concatenation(V1, V2, E1, E2, R1, R2, S1, S2)
    elif "--kleene" in args:
        V_new, E_new, R_new, S_new = kleene(V1, E1, R1, S1)
    else:
        print("Please enter a valid flag: --union, --concatenation, or --kleene\n")

    print("Here is the new CFG:")
    print_func(V_new, E_new, R_new, S_new)

    V_regex, E_regex, R_regex, S_regex = regex_solver()

    print("Here is the regex conversion of the string: 0 U 10(000)*")
    print_func(V_regex, E_regex, R_regex, S_regex)
    

def union(V1, V2, E1, E2, R1, R2, S1, S2):
    S_union = "S_union"

    V_new = []
    V_new.extend([val for val in V1])
    V_new.extend([val for val in V2 if val not in V_new])
    V_new.append(S_union)

    E_new = []
    E_new.extend([val for val in E1])
    E_new.extend([val for val in E2 if val not in E_new])

    R_new = defaultdict(list)
    R_new[S_union].extend([S1, S2])
    R_new.update(R1)
    R_new.update(R2)

    return V_new, E_new, R_new, S_union


def concatenation(V1, V2, E1, E2, R1, R2, S1, S2):
    S_concat = "S_concat" 

    V_new = []
    V_new.extend([val for val in V1])
    V_new.extend([val for val in V2 if val not in V_new])
    V_new.append(S_concat)

    E_new = []
    E_new.extend([val for val in E1])
    E_new.extend([val for val in E2 if val not in E_new])

    R_new = defaultdict(list)
    R_new[S_concat].append(S1.strip() + S2.strip())
    R_new.update(R1)
    R_new.update(R2)

    return V_new, E_new, R_new, S_concat


def kleene(V1, E1, R1, S1):
    S_kleene = "S_kleene"

    V_new = []
    V_new.extend([val for val in V1])
    V_new.append(S_kleene)

    E_new = []
    E_new.extend([val for val in E1])

    R_new = defaultdict(list)
    R_new[S_kleene].append(S_kleene.strip() + S1.strip())
    R_new[S_kleene].extend( 'ε')
    R_new.update(R1)

    return V_new, E_new, R_new, S_kleene

def regex_solver():
    #Solving for 0 ∪ 10(000)*, as in part (d)
    #Regex for the '0' 
    S1 = 'A'
    E1 = ['0', '1']
    R1 = {}
    R1['A'] = '0'
    V1 = ['A']

    S2 = 'B'
    E2 = ['0', '1']
    R2 = {}
    R2['B'] = '10'
    V2 = ['B']

    S3 = 'C'
    E3 = ['0', '1']
    R3 = {}
    R3['C'] = '000'
    V3 = 'C'

    v_kleene, e_kleene, r_kleene, s_kleene = kleene(V3, E3, R3, S3)
    v_concat, e_concat, r_concat, s_concat = concatenation(V2, v_kleene, E2, e_kleene, R2, r_kleene, S2, s_kleene)
    v_union, e_union, r_union, s_union = union(V1, v_concat, E1, e_concat, R1, r_concat, S1, s_concat)

    return v_union, e_union, r_union, s_union


def print_func(V_new, E_new, R_new, S_new):

    print(f'The new set of non-terminals is: {V_new}')
    print(f'The new set of terminals is: {E_new}')
    print(f'The new set of rules is: {dict(R_new)}')
    print(f'And, the new start symbol is {S_new}')
    print("\n")


if __name__ == "__main__":
        main()
