

#GET NAME

# const getName = () => {
#   let name = prompt("what is your name?");
#   return name;
# };


a = "what is your name?"
print(a)





#REVERSE IT

# const reverseIt = () => {
#   let string = "a man, a plan, a canal, frenemies!";

#   let reverse = "";

#   for (let i=0; i < string.length; i++) {
#     reverse += string[string.length - (i+1)];
#   };

#   alert(reverse);
# };


string = "a man, a plan, a canal, frenemies!" # define the tring we want to reverse
 reverse = "" # this is an empty string that will hold the reversed version

for letter in string: # loop: for every 'letter' in the string
    reverse = letter + reverse # variable = reverse : we want the loop to take the letter it's on and place it infront of the empty reverse string

print(reverse)








#SWAP EM

# const swapEm = () => {
#   let a = 10;
#   let b = 30;
#   let temp;

#   temp = b;
#   b = a;
#   a = temp;

#   alert("a is now " + a + ", and b is now " + b);
# };


#ver.1
a = 10
b = 30
c = 'temp'

a = 'temp'
b = 10
c = 30

print ("a is now " + a + ", and b is now " + str(b))


#ver.2
a = 10
b = 30
c = 'temp'

a, b, c = c, a, b

print ("a is now " + a + ", and b is now " + str(b))







#MULTIPLY ARRAY/LIST

# const multiplyArray = (ary) => {
#   if (ary.length == 0) { return 1; };

#   let total = 1;
#   // let total = ary[0];

#   for (let i=0; i < ary.length; i++) {
#     total = total * ary[i];
#   };

#   return total;
# };



def multiply_array(ary): # the function is called multiply_array with a parameter of ary (list of numbers)
    if ary == []: # if (ary.length == 0)
        return 1 # { return 1; };

    a = 1 # let total = 1;

    for number in ary: # for (let i=0; i < ary.length; i++)
        a = a * number # total = total * ary[i];

    return a # return total;

print(multiply_array([]))










#FIZZ BUZZER

# const fizzbuzzer = (x) => {
#   if( x%(3*5) == 0 ) {
#     return 'fizzbuzz'
#   } else if( x%3 == 0 ) {
#     return 'fizz'
#   } else if ( x%5 == 0 ) {
#     return 'buzz'
#   } else {
#     return 'archer'
#   }
# }


def fizzbuzzer(x):
    if x % (3*5) == 0:
        return "fizzbuzz"
    elif x % 3 == 0:
        return "fizz"
    elif x % 5 == 0:
        return "buzz"
    else:
        return "archer"





#NTH FIBONACCI

# const nthFibonacciNumber = () => {
#   let fibs = [1, 1];
#   let num = prompt("which fibonacci number do you want?");

#   while (fibs.length < parseInt(num)) {
#     let length = fibs.length;
#     let nextFib = fibs[length - 2] + fibs[length - 1];
#     fibs.push(nextFib);
#   }

#   alert(fibs[fibs.length - 1] + " is the fibonacci number at position " + num);
# };




def nth_fibonacci_number():
    fibs = [1, 1] # let fibs = [1, 1]

    num = input("Which fibonacci number do you want? ") # the input will show the string, what ever the user inputs will be the value
    num = int(num) #this line then converts the user's input into an actual number using int

    while len(fibs) < num: # while (fibs.length < parseInt(num))
        length = len(fibs) # let length = fibs.length;
        next_fib = fibs[length - 2] + fibs[length - 1] # let nextFib = fibs[length - 2] + fibs[length - 1];
        fibs.append(next_fib) # fibs.push(nextFib);

    print(str(fibs[len(fibs) - 1]) + " is the fibonacci number at position " + str(num)) #alert(fibs[fibs.length - 1] + " is the fibonacci number at position " + num);

nth_fibonacci_number()








#SEARCH ARRAY/LIST

# const searchArray = (array, value) => {
#   for(let i = 0; i < array.length-1; i++) {
#     if(array[i] == value) {
#       return true;
#       break;
#     }
#   }
#   return -1;
# };


def search_array(array, value): # const searchArray = (array, value) =>
    i = 0 # let i = 0
    while i < len(array) - 1: # for(let i = 0; i < array.length-1; i++)
        if array[i] == value: # if(array[i] == value)
            return True # return true;
        i = i + 1
    return -1 # return -1;




#PALINDROME

# const isPalindrome = (str) => {
#   for(let i = 0; i < str.length/2; i++){
#     if(str[i] != str[str.length-i-1]){
#       return false;
#       break;
#     }
#   }
#   return true;
# };


def is_palindrome(str): # const isPalindrome = (str) =>
    i = 0 # let i = 0
    while i < len(str) / 2: # for(let i = 0; i < str.length/2; i++)
        if str[i] != str[len(str) - i - 1]: # if(str[i] != str[str.length-i-1])
            return False # return false;
        i = i + 1
    return True # return true;





#HASDUPES

# const hasDupes = (arr) => {
#   let obj = {};
#   for (i = 0; i < arr.length; i++) {
#     if(obj[arr[i]]) {
#       return true;
#     }
#     else {
#       obj[arr[i]] = true;
#     }
#   }
#   return false;
# };


def has_dupes(arr): # const hasDupes = (arr) =>
    obj = {} # let obj = {}
    i = 0
    while i < len(arr): # for (i = 0; i < arr.length; i++)
        if arr[i] in obj: # if(obj[arr[i]])
            return True #  return true;
        else: # else {
            obj[arr[i]] = True # obj[arr[i]] = true;
        i = i + 1
    return False # return false;
