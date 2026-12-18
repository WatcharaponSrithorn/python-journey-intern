# 🗺️ Roadmap_fundamental
A learning log for tracking my basic Python learning progress, including the topics I learn and review, practice activities, and learning dates. It helps me build consistent practice habits and prepare for an IT internship.
---

## 0101. Basics

| Sub-Topics |
|---|
| Basic Elements of Statements and Syntax |
| Data type basic , Varible , Casting data type |
| Input/Output |

**Learning Log :**
>
| Date | Topics Reviewed | Learning Notes |
|---|---|---|
| 2026.09.25 | Introduction | <br> Python runs on an **interpreter**. <br> **Advantages:** It supports multiple operating systems, is open source, supports OOP, and has many libraries. <br> Python does not require `;` or `{}` to end a statement. <br> Python files use the `.py` file extension. <br> Python requires **indentation** because it is important for defining the **scope** of the code. <br> You can check the installed Python version in the local computer's CMD by using: `python --version`
| 2026.09.26 | Comment | Use explain code , use temporarity cancelled to prevert from executing code <br> Commenting have 2 way <br> 1. Oneline comment use `#` <br> 2. Multiline comment use `"' '"` triple quotes |
| | Output | Use `print()` to display output on the screen. <br> Use `print()` with `( )` to display text. Strings must be inside `" "` or `' '`. <br> To print multiple items to display output on one line, use `print()` with `end=" "`. <br> Numbers do not need single or double quotes, and can perform mathematical operations inside `( )`.|
|  | Primitive Data Type | Type Number -> `int`, `float`, `complex` <br> Type Logic -> `bool` <br> Type String -> `str` <br> Type null -> `None` <br> can check data type use by `type()` inside specify value <br> Python must not setting data type can assign value to varible but if need specify can use by `int()`, `float()`, `str()`, `bool` |
|  | Type number | `int` is integer whole number without decimal <br> `float` is integer whole number have decimal or Floating point number <br> `complex` Numberical scientific to have `e` is power of 10 |
|  | Type String |`str` Use store text or character by use `" "` or `' '` |
|  | Type Logic | `bool` has only two values: `True` and `False`. programming need to know, <br> when compare two value for result return Value is Boolean is answer,<br> when run condition in if statement `if`, `else`, `elif`, <br> can use `bool()` inside `()` put value for check Boolean is `True` or `False` <br> Most values are `True` , but some values are `False` as except empty string `bool("")`,  value zero `0` value `None`. |
|  | Variable | <br> Python does not require a command to declare a variable, can assign a value directly using `variable = value`. <br> can assign multiple values to multiple variables in one line using `,`: `variable1, variable2 = value1, value2`. <br> can assign one value to multiple variables in one line using `=`: `variable1 = variable2 = value`.<br>`=` is the assignment operator. It assigns the value on the right to the variable on the left.|
|  | Rules naming Variable | names must start with a letter or an underscore `_`.<br> names must not start with a number. <br> names are case-sensitive.<br> names must not contain special characters, such as `{}`, `%`, or `^`. <br> names must not contain spaces.<br> names must not be the same as Python keywords. <br> **Tips for Naming Variables** <br>**Camel Case:** The first word starts with a lowercase letter, and each following word starts with an uppercase letter. <br> Example: `studentName`<br>**Pascal Case:** Each word starts with an uppercase letter.<br>Example: `StudentName`<br>**Snake Case:** Words are separated by an underscore `_`.<br>Example: `student_name`|
|  | Input | Receive data from the user through the keyboard and store it in a variable `varible = input()`. <br> can define the data type of the input value by using **type casting**, such as `variable = int(input())`. <br>The `input()` function always returns the input value as a string (`str`).|
|  | Casting | Use a data type name to convert a variable to the required data type.<br> `float(varible)` `str(int)` `str(5)` <br>If the original data type is `float` and you cast it to `int`, the decimal part will be discarded.|
| 2026.09.27| F-String | F-String `f" string "`can insert a variable in `" "` by put `{}` `f" name {variable}"` <br> can math inside `f"{5+3}"` <br> can format decimal numbers`f"price : {price:.2f}"` <br> Short and easy to read. |
|  | Variable <br>(Additional) | variable can store multiple lines of text.  on varible by use `variable = (" text 1 "\n " text 2 ")` by `\n` is start new line |
|  | `\` (Backslash) | `\n` new line , `\t` it is Tab, `\` End of line of code for code long <br> if will path file must use `r"C:\Users\test"`|
|---|---|---|

**Code Practice :**
| Date | File Code | Learning Log | About |
|---|---|---|---|
| 2026.09.27 | [01_self_intro.py](./01_fundamentals/0101_basics/01_self_intro.py) | [Learning Log](./01_fundamentals/0101_basics/learning_log_01_self_intro.md) | Uses print() |
| 2026.09.29 | [02_BMI_Calculator.py](./01_fundamentals/0101_basics/02_BMI_Calculator.py)|[Learning Log](./01_fundamentals/0101_basics/learning_log_02_BMI_Calculator.md)| using input(), Casting , Using f-string|
| 2026.09.30 | [03_shopping_receipt.py](./01_fundamentals/0101_basics/03_shopping_receipt.py) |[Learning Log](./01_fundamentals/0101_basics/learning_log_03_shopping_receipt.md)|Using `input()` , casting , show display for readable|
| 2026.10.01 | [04_Customer_CSV_Formatter.py](./01_fundamentals/0101_basics/04_Customer_CSV_Formatter.py) |[Learning Log](./01_fundamentals/0101_basics/learning_log_04_Customer_CSV_Formatter.md)|Using `in`, logic `csv`comma (,)|
|---|---|---|

---

## 0102. Control Flow

| Sub-Topics |
|---|
| Operators |
| Match Statement  |
| if, elif, else |
| for, while |

**Learning Log :**
>
| Date | Topics Reviewed | Learning Notes |
|---|---|---|
| 2026.10.03 | Operator | Oprerator is perform on variable and value by <br> **Arithmetic** use with number value to perform mathematic `+` add, `-` substrac, `*` multi, `/` divis, `%` moduls, `**` power, `//`fool divis return integer <br> **Assignment** perform same Arithmetic is reduce to form `+=`, `-=`, `*=`, `/=`, `%=`, `**=`, `//=`  <br> **Logical** Ues combie condition statement `and` True and True is value True always , `or` False or False is value False always , `not` opposite,  <br> **Comparison** Use to compare 2 value `==` equal , `!=` not equal, `<` less than, `>` more than , `<=`less than or equal, `>=`more than or equal <br> **Identity** Use compare object with same memory location return is `True` or `False`, `is`, `is not` <br> Differance between `is` check both variable to same in memory and `==` check value of both variable equal <br> **Membership** Use check value in variable have this value is element in variable and can chaeck also work with String  |
|  | if Statement | if Statement is statement logicalcal condition <br> `if` use when have 1 condition and if condition is True will perform inside statement but must indent because to define scope <br> `else` use when have 2 condition and perform inside statement when if is False `elif` Use when have more than 2 condition and can have `elif` more than 1 statement and perform when previous condition not True |
|  | Ternary if | Use when have one statement to execute need result is True or False by have 2 condition |
|  | Nested if | `if` Statement can have if inside if by have if main and if sub and will execute if main before |
|  | Pass | `if` can not empty must inside have statement But can put `pass` inside `if` statement for execute no error |
| 2026.10.05 | Match Statement | Requires `Python 3.10` or Higher by similar `if` Statement by use command `case` is compare value from top to bottom is pattern and match then stop <br> **Literal** is match statement normal to compare constant `int` `str` compare use `=`,`==` and `None` `True` `False` compare use `is` <br>**Wildcard** similar `else` use `_` underscore is match anyting , use when not care about value is defualt <br> **Capture** take varible put in `case variable :` should put it at end pattern <br> **Guard** Extra condition because take `if` Statement append value will to match `Case "2" if variable = 50` <br> **OR** is `or` Operator by use | pipe in case <br> **Sequence** use with `List` and `Tuple` <br> **Mapping** use with `dictionary`|
| 2026.10.07 | While Loop | While loop is repeat a block code by condition is `True` <br> If the condition is `False`, loop will stops. <br> is Pre-test loop will check condition before run in block code <br> Format While loop <br> - Declare a counter variable, such as i, before the loop. Update or Countdown the counter inside the loop to prevent an infinite loop. <br> - While loop use with Comparison Operator or Logical Operator <br> - `while True:` creates an infinite loop. must use `break` mean stop loop and out from loop `continue` mean skip current iteration and start next satatement in iteration |
| 2026.10.09 | For loop | For loop repeats a block of code `for` by have `in` check each item in a sequence. The loop stops when there are no more items. <br> A for loop can use range() to repeat a block of code a specific number of times. `range(start,stop,step)` <br> - If start is not specified, the default value is 0. <br> - If step is not specified, the default value is 1. <br> for loop can use whit `list`, `tuple`, `set`, `sting` can use enumerate() function get index and value of each item in a `list`, `tuple`, `set`, `sting` <br> if..elif..else can use inside for loop |

**Code Practice :**
| Date | File Code | Learning Log | About |
|---|---|---|---|
|2026.10.04 | [05_Customer_Data_Validator.py](./01_fundamentals/0102_control_flow/05_Customer_Data_Validator.py) | [Learning Log](./01_fundamentals/0102_control_flow/learning_log_05_Customer_Data_Validator.md) |if elif else Operator input Casting|
|2026.10.04 | [06_Customer_Tier_Classifier.py](./01_fundamentals/0102_control_flow/06_Customer_Tier_Classifier.py) | [Learning Log](./01_fundamentals/0102_control_flow/learning_log_06_Customer_Tier_Classifier.md) | Nested if input Casting|
| 2026.10.07 |[07_Import_File_Router.py](./01_fundamentals/0102_control_flow/07_Import_File_Router.py)| [Learning Log](./01_fundamentals/0102_control_flow/learning_log_07_Import_File_Router.md) | Match Statement, Try .split(".") Use if/else|
| 2026.10.08 |[08_API_Pagination_Simulator.py](./01_fundamentals/0102_control_flow/08_API_Pagination_Simulator.py)|[Learning Log](./01_fundamentals/0102_control_flow/learning_log_08_API_Pagination_Simulator.md)|while loop, Varible constant, if..else |
| 2026.10.09 |[09_Sales_Row_Checker.py](./01_fundamentals/0102_control_flow/09_Sales_Row_Checker.py)|[Learning Log](./01_fundamentals/0102_control_flow/learning_log_09_Sales_Row_Checker.md)|for loop, if..else, Accumulator Pattern |
---

## 0103. data_structure

| Sub-Topics |
|---|
| List, function manage List |
| Tuple, Set |
| Dictionary function manage Dictionary |

**Learning Log :**
>
| Date | Topics Reviewed | Learning Notes |
|---|---|---|
| 2026.10.11 | Additional : String | **Concatenation** <br> Use the `+` operator to join two or more strings <br> **Slice** <br> - Use `variable[index]` to access a character at a specific index. <br> - Use `variable[start:end]` to get a part of a string. The start index is included, but the before end index to specify <br> - can use a for loop to access each character in a string <br> **Modify String** <br> - `.upper()` converts all letters in a string to uppercase. <br> - `.lower()`converts all letters in a string to lowercase. <br> - `.startswith("...")` checks whether a string starts with a specific value by returns `True` or `False`. <br> - `.endswith("...")` checks whether a string ends with a specific value by returns `True` or `False`. <br> - `.find("...")` searches for a specific string and returns its first index. It returns -1 if the string is not found. <br> - `.count("...")` counts how many times a specific substring appears in a string. <br> - `.replace("old,new")` replaces occurrences of the old string with the new string. <br> - `.strip()` removes whitespace from the beginning and end of a string. <br> - `len(variable)`  returns  number of characters in a string. <br> - `.split(",")` splits a string at each to specify in `()` by retrun is `list` |
| 2026.10.15 | List | A list is used to store multiple items in one variable. <br> **Mixed data types**: A list can store different data types.<br>**Ordered**: Items have a specific order.<br> **Allows duplicate values**: A list can contain duplicate items.<br>**Changeable**: Items can be added, removed, or changed.<br> How to create a list : Create a list by using square brackets []. Each item in a list is called an element, and each element has an index.<br> **Manage List** <br> **Concatenation** Similar to `strings`, lists use the `+` operator to join two lists.<br> **Accessing list** <br> - Use an index to access an item in a list or a range of items. <br> - Use a `for` loop to read each item in a list. <br> - Use `in` to check an item exists in a list. <br> **Modifying a list** <br> - `variable[index] = value` to change the value of an item at a specific index or `variable[start:end] = [value1, value2,..]` to replace a range of items with multiple values. <br> **List Comprehension**  List comprehension is a short way to create a new list from an existing iterable <br> `variable_new = [item for item in list if condition]` <br> **Function of List** `varible_list.namefunction()` <br> *adding item* <br>`.append(elemant)` => Add one item to the end of a list. <br> `.extend([e1,e2,e3,...])` => Add multiple items from an iterable to the end of a list. <br> `.insert(index,element)` =>  Insert an item at a specific index. *remove* <br> `.clear()` => Remove all items from a list. The list becomes empty. <br> `.pop(index)` => Remove and return the item at the specified index. If no index is specified, remove and return the last item. <br>`.remove(element)` => Remove the first occurrence of the specified item from a list. *other item* <br> `.count(element)` => Count how many times at sepecify an item appears in a list. <br> `.sort()` =>  Sort the list in order by default. <br> Use `.sort(reverse=True)` to sort from highest to lowest. <br>`.reverse()` => Reverse the order of items in a list. |
| 2026.10.17 | Tuple | Similar to a `list`. A tuple stores multiple values in one variable. <br> - Create a tuple using `()` Separate items with commas. <br> - **Mixed data types**, **Ordered**, **Allows duplicate values** similar to a `list` but not **Unchangeable** same list. <br> - Access tuple items using an index `[n]`. The index starts at `[0]`. Negative indexes are also allowed.<br> - Use slicing to select part of a tuple.<br> - A tuple is unchangeable, so cannot change its items directly. but can convert it to a list, make changes, and convert it back to a tuple. <br> - The main tuple methods are `.count(element)` => Return number of specify value occurs in tuple and `index(element)` => Search tuple at specify value and return position it found.<br> - Use `for`, `in`, `len()` with tuples.<br> - Use unpacking to assign tuple items to separate variables.<br> - Use `+` to join tuples and `*` to repeat tuple items.|
| 2026.10.18 | Set | A `set` stores values without duplicates , A set does not index a fixed element order. A set can be changed by adding or removing elements. However, cannot change element directly. must remove it and add a new one. cannot access its elements by index but can access by `for` loop <br> Create a set by placing comma-separated values inside `{}` curly braces or `set()` function converts an iterable, such as a list or tuple, into a set and need  create empty set must use `set()` because `{}` creates an empty dictionary. <br> **Adding Elements** <br> `add(element)` => method adds one element to a set. <br> `update([element])` => method adds elements from an iterable, such as a list, tuple, or another set. <br> **Removing Elements** <br> `remove(element)` => method removes a specified element from a set. <br> `discard(element)` =>  method removes an element but it does not raise an error if the value is missing. <br> `clear()` => method removes all elements but leaves the variable as an empty set. <br> **Set Operations** <br> - *Union* returns combines the elements of both sets and keeps only unique values. `.union()` method or will ues pipe `\|` <br> - *Intersection* returns the elements that exist in both sets. `.intersection()` method or will ues `&` <br> - *Difference* returns elements that are in the left set but not in the right set. `.difference()` method or will ues `-` |
| 2026.10.20 | Dictionary | dictionary has main features. <br> **Key-Value Pairs**, **Mutable**, **Unique Key** Each key must be unique. **Order**, **Flexible Values** <br> create a dictionary in several ways Use `{}` `variable = { "key": value}`, use the `dict()` function `variable = dict( "key": value,  "key": value)` <br> **Accessing Data** can use a key inside `[]` square brackets to get its value. compare key is Index. If the key does not exist will `KeyError` <br> **Mutable data** Add new data `variable["key"] = value` , Edit assigning a new value updates `varible["key_old"] = new_value`  <br> **Function of Dic** <br>`.get(key)` method get value and can return a default value <br> `.update({key:value, key:value})` method adds or updates several keys at once. <br> `.clear()` Remove all items. <br> `.pop("key")` Remove a key and return its value. <br> `.keys()` Get all keys. <br> `.values()` Get all values. <br> `.items()` Get all key-value pairs. <br> `len(variable)` Count the key-value pairs. <br> `.copy()` Create copy one more .|
|---|---|---|

**Code Practice :**
| Date | File Code | Learning Log | About |
|---|---|---|---|
| 2026.10.12 |[10_Customer_Contact_Cleaner.py](./01_fundamentals/0103_data_structure/10_Customer_Contact_Cleaner.py)|[Learning Log](./01_fundamentals/0103_data_structure/learning_log_10_Customer_Contact_Cleaner.md)|string method basic, if..else, input |
| 2026.10.15 |[11_Order_ID_Batch_Cleaner.py](./01_fundamentals/0103_data_structure/11_Order_ID_Batch_Cleaner.py)|[Learning Log](./01_fundamentals/0103_data_structure/learning_log_11_Order_ID_Batch_Cleaner.md)|list methods basic, string methods basic, if..else, for loop |
| 2026.10.17 |[12_Sales_Row_Tuple_Validator.py](./01_fundamentals/0103_data_structure/12_Sales_Row_Tuple_Validator.py)|[Learning Log](./01_fundamentals/0103_data_structure/learning_log_12_Sales_Row_Tuple_Validator.md)|Tuple, `for` loop, `if..else`, String method, list method |
| 2026.10.18 |[13_Customer_ID_Reconciliation.py](./01_fundamentals/0103_data_structure/13_Customer_ID_Reconciliation.py)|[Learning Log](./01_fundamentals/0103_data_structure/learning_log_13_Customer_ID_Reconciliation.md)|`set` , `set` operator <br> for , lits of tuple, lite and String method, if..else|
| 2026.10.22 |[14_Category_Sales_Summary.py](./01_fundamentals/0103_data_structure/14_Category_Sales_Summary.py)|[Learning Log](./01_fundamentals/0103_data_structure/learning_log_14_Category_Sales_Summary.md)|`Dictionary` , Dictionary function, `for` loop, `if..else`|
| 2026.10.24 |[15_Daily_Order_Pipeline.py](./01_fundamentals/0103_data_structure/15_Daily_Order_Pipeline.py)|[Learning Log](./01_fundamentals/0103_data_structure/learning_log_15_Daily_Order_Pipeline.md)|`string methods` , `for` loop, `for` loop, `if/elif/else`, `list`, `tuple`, `set`, `dict`, f-string, casting|
|---|---|---|---|

---

## 0104. functions

| Sub-Topics |
|---|
| Creating Functions |
| Functions with Parameters, Functions with Default Parameters |
| Arguments (args and kwargs) |
| Functions with Return Values |
| Functions with Parameters and Return Values |
| Lambda Functions |
| Variable Scope |

**Learning Log :**
>
| Date | Topics Reviewed | Learning Notes |About |
|---|---|---|---|
| 2026.11.08 | Function | A function is group code that specific job , can use if many time without writing sane code again <br> **Naming rules** <br> Name of function should not be repeated, and use letter, number, underscore but it dose not start with number <br> Give it meaningful name, it is popular naming by `Camel Case` by Verb + Noun (Popular verbs as show, calculate, get, check, create, update, delete)  <br>  **Creating Functions** In python use `def` is Define as per name of function and Curly brackets `()` finish `:` inside function indent stayement block code <br> `def name_func():`<br>   `// statement code operate` <br> Calling use function `name_func()`|---|
|  | Function Normal | A basic function dose not recive any input. It run code inside function when call it |---|
|  | Function Parameter | A parameter is variable inside function. It receive value when call function by send argument go to function and can have many parameter but argumetn will equal to define parameter <br> Argument = Value sent to a function <br> Parameter = Variable that receives form argument and is used inside a function (Local variable). |---|
| | Function Default value | A default value is value given to parameter. If do not send value (Argument) into function will use default value to define automatic. <br>`Note` : Write normal parameters first, then parameters with default values. |---|
| 2026.11.09 | Argument | A argument have 2 format <br> `(*args)` allows function to receive many argument <br> - It can receive many value <br> - Value is store in `tuple` access data by index <br> `(**kwargs)` allows function to receive many keyword argument <br> - Each argument has name is `key = value` <br> - Value is store in `dictionary` access data by `key` |---|
| | Function Return | `return` is command in function by send value back out from function <br> - It send result from run process in function <br> - can use result to return in other part of Program <br> - Function stop when it reaches `return` |---|
| | Function with Parameter and Return value | Function to combie parameter with return <br> - Function receive value, process it, and return result|---|
| 2026.11.10 | Lambda Function | Lambda function is small function without a name. It uses the `lambda` keyword instead of `def`. <br> `lambda parameters: expression` <br> lambda → รับข้อมูล → : → ประมวลผลและส่งค่ากลับ <br> - lambda creates for small function one expression. <br> - parameters receive data. <br> - expression processes data and returns a result.|---|
| | Lambda with map() | `map()` applies a function to every item in a collection (list or tuple). <br> It is useful when want to change or process every item. <br> `variable_map = map(lambda parameters : process, iterable)`|---|
| | Lambda with filter() | `filter()` selects items that match a condition (list or tuple). <br> It keeps items when the condition is True. <br> `variable_filter = map(lambda parameters : condition, iterable)` |---|
| | Lambda with sorted() | `sorted()` sorts items in a specific order in list of dictionary and can use key to choose the sorting rule. <br> `variable_sorted = sorted(iterable, key=lambda item: item["key"], reverse=False)` <br> `key=` Sorting key <br> `lambda` Create a small function <br> `item` is parameter receive one item <br> `item["key"]` get value in key to specify <br> `reverse=False` changes the sorting direction. `False` less -> more `Ture` more -> less |
| 2026.11.29 | Variable Scope | Scope is the area where a variable can be used in a program. Scope helps us understand where variables are created and where they can be used. <br> Types of Scope <br> Local - variable inside a function. <br> Global - variable outside a function.<br> - function can read a global variable. <br> `Global` Keyword  - allows function to change global variable.|---|
|---|---|---|---|

**Code Practice :**
| Date | File Code | Learning Log | About |
|---|---|---|---|
| 2026.11.08 |[16_Daily_Order_Check.py](./01_fundamentals/0104_functions/16_Daily_Order_Check.py)|[Learning Log](./01_fundamentals/0104_functions/learning_log_16_Daily_Order_Check.md)| `def`, `parameter`, `default parameter`, `string method` basic, `if..else`, `for` loop, `list of tuple`|
| 2026.11.09 |[17_Daily_Order_Report.py](./01_fundamentals/0104_functions/17_Daily_Order_Report.py)|[Learning Log](./01_fundamentals/0104_functions/learning_log_17_Daily_Order_Report.md)| `return`, `*args`, `def`, `parameter`, `default parameter`, `string method` basic, `if..else`, `for` loop, `list of tuple`|
| 2026.11.11 |[18_Order_Report_v2.py](./01_fundamentals/0104_functions/18_Order_Report_v2.py)|[Learning Log](./01_fundamentals/0104_functions/learning_log_18_Order_Report_v2.md)| `**kwargs*`, `return`, `*args`, `def`, `parameter`, `default parameter`, `string method` basic, `if..else`, `for` loop, `list of tuple`|
| 2026.11.14 |[19_Daily_Data_Load_Report.py](./01_fundamentals/0104_functions/19_Daily_Data_Load_Report.py)|[Learning Log](./01_fundamentals/0104_functions/learning_log_19_Daily_Data_Load_Report.md)| `**kwargs*`, `return`, `*args`, `def`, `parameter`, `default parameter`, `string method` basic, `if..else`, `for` loop, `list of tuple`|
| 2026.11.30 |[20_Job_Log_Report.py](./01_fundamentals/0104_functions/20_Job_Log_Report.py)|[Learning Log](./01_fundamentals/0104_functions/learning_log_20_Job_Log_Report.md)| variable scope (local, global), lambda with `sorted`, `filter`, and `map` |
|---|---|---|---|
---

## 0105. File.io

| Sub-Topics |
|---|
| File (open, write, read) |
| Reading and writing file text / CSV |

**Learning Log :**
>
| Date | Topics Reviewed | Learning Notes |About |
|---|---|---|---|
|---|---|---|---|

**Code Practice :**

---