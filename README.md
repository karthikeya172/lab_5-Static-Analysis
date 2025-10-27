# lab_5-Static-Analysis

## Final Known Issue Table

| **Issue** | **Type** | **Line(s)** | **Description** | **Fix Approach** |
|------------|-----------|-------------|------------------|------------------|
| Mutable default argument | Code Quality | 8 | Function used `[]` as a default argument, which is shared across calls | Changed default to `None` and initialized inside the function |
| Bare `except` used | Reliability / Error Handling | 19 | Broad exception handler `except:` hides all exceptions | Replaced with a specific exception type (`except KeyError:`) |
| Use of `eval()` | Security | 59 | `eval()` can execute arbitrary or malicious code | Removed unsafe `eval()` usage entirely |
| File handling without context manager or encoding | Maintainability | 26, 32 | Files opened with `open()` without specifying `encoding` or using `with` | Used `with open(..., encoding="utf-8")` for safe file operations |
| Non–snake_case function names | Style / PEP 8 Compliance | multiple | Functions like `addItem`, `removeItem`, etc., did not follow naming conventions | Renamed to `add_item`, `remove_item`, etc. |
| Missing docstrings | Documentation | multiple | Module and functions lacked proper documentation | Added concise, descriptive module and function docstrings |
| Use of global variable | Design / Maintainability | 69 | Use of `global stock_data` made code less modular | Refactored code to pass and return `stock_data` explicitly between functions |

# Summary of Changes Made

- Removed the use of the `global` keyword by redesigning functions to pass and return `stock_data` explicitly.  
- Eliminated the insecure use of `eval()` to prevent potential code injection vulnerabilities.  
- Replaced the broad `except:` block with a specific `except KeyError:` for safer and clearer error handling.  
- Updated file operations to use `with open(..., encoding="utf-8")` for proper resource management and encoding safety.  
- Renamed all CamelCase function names (`addItem`, `removeItem`, etc.) to `snake_case` (`add_item`, `remove_item`, etc.) to comply with PEP 8.  
- Added descriptive docstrings for the module and all functions to improve code readability and maintainability.  
- Replaced mutable default arguments (`[]`) with `None` and initialized them safely inside functions.  
- Introduced a `main()` function as the structured entry point for program execution.  
 

