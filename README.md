This is the extra credit for Problem 5 on Exam 2. By Jack Roberts. NetID: jrober27

Solution to Parts A-C:
I made an algorithm that takes in a .csv file with two CFGs in a comma-separated order. The first CFG has compoents V1, E1, R1, and S1; the second CFG has components V2, E2, R2, and S2. The first column of each line of the .csv should be labeled to indicate which CFG component it corresponds to. After that, all inputs can come in a comma-separated order. Inputs and outputs for the rules are separated using ">".

The user can use the default input.csv file, which provides two sample CFGs. The user can also choose to specify a different .csv file in the command line. Additionally, the user can use the flags --union, --concatenation, or --kleene to indicate which operations to perform on the inputted CFGs. I made three separate functions (i.e. union, concatenation, and kleene) to perform all of the necessary operations on the data.

Solution to Part D:
To solve part (d) using my algorithms, I created a regex_solver() function. I split the regular expression 0 U 10(000)* along its natural boundaries by creating three mini CFGs to handle the 0, the 10, and the 000, respectively. I first called the kleene function on the 000 CFG, which converted it to a CFG for (000)*. I then called the concatenation function on the 10 and (000)* CFGs, which concatenated the CFGs into a larger CFG representing the expression 10(000)*. Finally, I called the union function on the 0 and 10(000)* CFGs, which created a larger CFG representing the entire regex expression, 0 U 10(000)*. The regex_solver() function is called automatically in every run of the code.

At the end, the results of the initial union, concatenation, and/or kleene star operations is outputted. Additionally, the solution to 0 U 10(000)* is outputted in the subsequent lines.