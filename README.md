# pyco - Python course

Verified on Python 3.15 - <https://www.python.org/downloads/>

## Part 1 - [Fundamental concepts](p1)

### 1.1 - [Foundation](p1/m1_foundation/README.md)

- IO: print() and input()
- Variables
- Objects and types
- Dynamic typing and None

### 1.2 - [The string data type](p1/m2_string/README.md)

- Literal string, f-string, format(), r-string
- String as iterable - accessed by iterator (for-in)
- String as immutable sequence: operator [], method index(), operator in
- Slicing on string (immutable sequences)
- Concatenation and repetition by + and *
- Some commonly used string methods

### 1.3 - [Numeric types](p1/m3_number/README.md)

- bool, int, float
- Cast to a numeric type
- Arithmetic operators
- Assignment operators
- Precedence and associativity
- Relational operators
- Logical operators

### 1.4 - [Control Flow](p1/m4_control_flow/README.md)

- Compound instructions, indentation, pass
- Conditional statements: if - elif - else
- Conditional expression: if - else
- Chained comparisons
- While loop
- For loop - the range() builtin function
- Jump in loop by break, continue, return
- Else in a loop statement

## Part 2 - [Basic Data Structures](p2)

### 2.1 - [List](p2/m1_list/README.md)

- Mutable resizable sequence for the array ADT
- Literal definition and constructor
- Editing by methods and statement del
- Ordering by builtin sorted() and method sort()
- Unordering by random shuffle(), reversing by method reverse()
- List comprehension
- Shallow copy and deep copy

### 2.2 - [Tuple](p2/m2_tuple/README.md)

- Kind of an immutable list
- Literal definition
- Generator expression to emulate a tuple comprehension

### 2.3 - [Dictionary](p2/m3_dict/README.md)

- Mutable collection of key-value pairs implementing the hashtable ADT
- Literal definition, constructor function, dictionary comprehension
- Accessing components by operator (not) in, [], method get()
- Editing components by assignment, setdefault(), pop(), ...
- Views by items(), keys(), values()
- Copies by copy(), dict(), deepcopy()
- Update by update() and merge by operator |

### 2.4 - [Set](p2/m4_set/README.md)

- Kind of a dictionary but with key-only elements
- Literal definition, constructor function, set comprehension
- Set as iterable: len(), (not) in, for-in
- Set editing
- Set theory

## Part 3 - [Modularization](p3)

### 3.1 - [Function](p3/m1_function/README.md)

- Definition: header and body, docstring, pass
- Parameters and arguments
- Passing arguments by position and by keyword
- Parameter separators keyword-only and positional-only
- Default parameter value
- Return value, or None
- Using iterators: iter(), next()
- Functional programming support
- Lambda expression as helper for map(), filter(), and sort()

### 3.2 - [Module](p3/m2_module/README.md)

- Import, from, as
- Search path: sys.path, PYTHONPATH
- Module __name__, the __main__ module
- Package, import module from package

### 3.3 - [Working with Standard Library Modules](p3/m3_standard_library/README.md)

- math: sqrt(), sin(), factorial(), ...
- random: random(), shuffle(), ...
- datetime: date, time, datetime, timedelta

### 3.4 - [Object-Oriented Programming](p3/m4_oop/README.md)

- Class: header and body
- Class body: docstring, attributes, methods
- Object: constructor and initializer
- Method: the self parameter
- The __init__ dunder
- The dot '.' operator
- Inheritance, super(), override
- Classes relation by issubclass()
- Object/class relation by isinstance()

## Part 4 - [Persistence](p4)

### 4.1 - [File](p4/m1_file/README.md)

- The os module
- The shutil module
- open() / close(), with
- print(), write()
- read(), readlines(), readline(), for - in
- pathlib.Path

### 4.2 - [Serialization](p4/m2_serialization/README.md)

- CSV
- Reading from XLS and XLSX
- JSON
- XML
- struct
- pickle
- protobuf

### 4.3 - [sqlite3](p4/m3_sqlite3/README.md)

- Connection: connect(), cursor(), close()
- Cursor: execute(), close()
- Parametrized query as a way to defend against SQL injection attack
- Cursor (result): fetchone(), fetchmany(), fetchall(), rowcount, lastrowid
- Transaction (Connection): commit(), rollback()

### 4.4 - [SQLAlchemy](p4/m4_SQLAlchemy/README.md)

- Engine: create_engine(), connect()
- Connection: execute(), text(), also for parameterized queries, close()
- CursorResult: fetchone(), fetchmany(), fetchall(), keys(), rowcount, lastrowid
- Transaction: Connection.begin(), commit(), rollback(), autocommit, Engine.begin()

### 4.5 - [OracleDB](p4/m5_oracle/README.md)

## Part 5 - [Deep Dive](p5)

### 5.1 - [Numbers](p5/m1_numeric_types/README.md)

- The Number hierarchy
- Built-in types: bool, int, float, complex
- Boolean: True/Truthy, False/Falsy; and, or, not, exor
- Integer: binary, octal, hexadecimal; underscore; division; module; power
- Float: literal definition; the constants epsilon, min, max, inf, nan
- Complex: real, imag, conjugate()
- Some useful built-in functions: abs(), divmod(), pow(), round()

### 5.2 - [String](p5/m2_string/README.md)

- Formatting in f-string
- Encode and decode
- Check: isalpha(), isdigit(), ...
- Search: find(), index(), ...
- Change: split(), join(), ...

### 5.3 - [Function](p5/m3_function/README.md)

- Packing and unpacking arguments
- Inner function and recursion
- Closure
- Decorator and class decorator
- Interaction with namespaces
- Some useful built-in functions: map(), filter(), reduce(), zip(), enumerate(), ...    

### 5.4 - [Object-Oriented Programming](p5/m4_oop/README.md)

- Class object and metaclass type
- Attributes and properties
- Private by naming convention and name mangling
- Methods: instance, class, static
- Special methods: __init__(), ...
- Multiple Inheritance: __bases__
- Method Resolution Order: mro() and __mro__
- Abstract Base Class (ABC) and @abstractmethod

### 5.5 - [Iterators](p5/m5_iterators/README.md)

- Iterables and iterators: __getitem__, __iter__, __next__
- Generator: yield, expression
- collections.abc: Iterable, Sized, Container, Reversible, Collection, Sequence
- Comprehension and generator for sequence definition
- Unpacking on iterables

### 5.6 - [The collections module](p5/m6_collections/README.md)

- Counter
- defaultdict
- namedtuple
- deque

## Part 6 - [Further Topics](p6)

### 6.1 - [Code robustness: Exception, Log, and Test](p6/m1_robustness/README.md)

- Exception: raise, try, except, else, finally
- Standard and custom exceptions
- Log: print() on stderr
- logging: getLogger(), debug(), ..., basicConfig()
- Unit Test
- unittest: assertions, discover tests
- VS Code and unittest

### 6.2 - [Design Patterns](p6/m2_design_patterns/README.md)

- Singleton
- Factory Method

### 6.3 - [Concurrency](p6/m3_concurrency/README.md)

- Multithreading vs multiprocessing
- threading
- multiprocessing
- Asynchronous programming: async def, await,
- asyncio: run(), create_task(), gather()

### 6.4 - [Web - REST API](p6/m4_web/README.md)

- Flask - Web framework
- requests
