# Evaluation case verification

Each reviewed snippet was executed in a subprocess with a five-second timeout and no shell. The verifier only runs the code stored in eval/cases.json; it does not add imports or network calls.

| Case | Language | Result | Observed check |
|---|---|---|---|
| py_name_error | python | MATCH | Expected NameError: name 'total' is not defined; observed NameError: name 'total' is not defined. |
| py_type_concat | python | MATCH | Expected TypeError: can only concatenate str (not "int") to str; observed TypeError: can only concatenate str (not "int") to str. |
| py_indent | python | MATCH | Expected IndentationError: expected an indented block after 'if' statement; observed IndentationError: expected an indented block after 'if' statement on line 1. |
| py_missing_key | python | MATCH | Expected KeyError: 'email'; observed KeyError: 'email'. |
| py_off_by_one | python | MATCH | Expected IndexError: list index out of range; observed IndexError: list index out of range. |
| py_missing_return | python | MATCH | Expected TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'; observed TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'. |
| py_scope | python | MATCH | Expected NameError: name 'message' is not defined; observed NameError: name 'message' is not defined. |
| py_mutable_default | python | MATCH | Expected behavior: Observed behavior: after the second call, first also contains 'b' because both results refer to the same list. Observed: ['a', 'b']. |
| py_none_method | python | MATCH | Expected AttributeError: 'NoneType' object has no attribute 'upper'; observed AttributeError: 'NoneType' object has no attribute 'upper'. |
| py_loop | python | MATCH | Expected behavior: Observed behavior: the loop keeps printing 0 and does not finish. Observed: timed out while printing 0 repeatedly. |
| js_undefined | javascript | MATCH | Expected ReferenceError: userName is not defined; observed ReferenceError: userName is not defined. |
| js_string_number | javascript | MATCH | Expected behavior: The result is '121' instead of 13 Observed: 121. |
| js_equality | javascript | MATCH | Expected behavior: Observed behavior: the condition assigns 42 and is true instead of checking answer's previous value. Observed: yes. |
| js_missing_return | javascript | MATCH | Expected behavior: Observed behavior: the calculation prints NaN because double returns undefined. Observed: NaN. |
| js_block | javascript | MATCH | Expected SyntaxError: Unexpected end of input; observed SyntaxError: Unexpected end of input. |
| js_none | javascript | MATCH | Expected TypeError: Cannot read properties of null (reading 'name'); observed TypeError: Cannot read properties of null (reading 'name'). |
| js_loop | javascript | MATCH | Expected behavior: Observed behavior: it prints 0 repeatedly and does not finish. Observed: timed out while printing 0 repeatedly. |
| js_function_call | javascript | MATCH | Expected behavior: Observed behavior: the console displays the function instead of the greeting it returns. Observed: [Function: greet]. |
| js_shared_reference | javascript | MATCH | Expected behavior: Observed behavior: both first and second print ['a', 'b'] after the mutation because they refer to the same array. Observed: [ 'a', 'b' ] [ 'a', 'b' ]. |
| py_assignment_condition | python | MATCH | Expected SyntaxError: invalid syntax; observed SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?. |

Mismatches are listed for author review; this script never edits eval/cases.json.
