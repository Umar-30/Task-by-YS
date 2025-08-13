# Part 1: Class Desing
class InvalidPasswordException(Exception):
    def __init__(self, message="Password must be at least 8 characters and include both letters and digit."):
        super().__init__(message)

class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password

# part 2: SOLID Principles

# single Responsibility & Open/Close principle

class password_rule:
    def validate(self, password):
        raise NotImplementedError("Subclasses should implemnet this method")
    
class Min_length_rule(password_rule):
    def validate(self, password):
        return len(password) >= 8
    
class Has_letter_rule(password_rule):
    def validate(self, password):
        return any(c.isalpha() for c in password)
    
class Has_digit_rule(password_rule):
    def validate(self, password):
        return any(c.isdigit() for c in password)

class userValidator:
    def __init__(self, rules):
        self.rules = rules
    
    def validate(self, user):
        for rule in self.rules:
            if not rule.validete(user.password):
                raise InvalidPasswordException()
            return True
        
# Dependency Inversion Principle

class Logger_interface:
    def log(self, message):
        raise NotImplementedError("Subclasses must implement log method")
    
class Consol_logger(Logger_interface):
    def log(self, message):
        print(f"[Console] {message}")

class File_logger(Logger_interface):
    def __init__(self, filename):
        self.filename = filename

    def log(self, message):
        with open(self.filename, 'a') as file:
            file.write(f"{message}\n")

# Application Logic
class Login_sytem:
    def __init__(self, validator, logger):
        self.validator = validator
        self.logger = logger
    
    def login(self, user):
        try:
            if self.validator.validate(user):
                self.logger.log(f"Login successful for user: {user.username}")
                return True
        except InvalidPasswordException as e:
            self.logger.log(f"Login failed for user: {user.username} - {e}")
            return False
# Example Usage
if __name__ == "__main__":
    user = User("Shagufta", "pass1234")
    rules = [Min_length_rule(), Has_digit_rule(), Has_letter_rule()]
    validator = userValidator(rules)
    logger = Consol_logger()

    Login_sytem = Login_sytem(validator, logger)
    Login_sytem.login(user)

# Part 3: Pytest Tests (in separate test file or module)
"""
import pytest
from secure_user import User, UserValidetor, min_length_rule, has_digit_rule, has_letter_rule, InvalidPasswordException

def test_valid_password():
    user = User("test", "abc12345")
    validator = UserValidator([min_length_rule(), has_digit_rule(), has_letter_rule()])
    assert validator.validate(user) == True

def test_invalid_password():
    user = User("test", "short")
    validator = UserValidator([min_length_rule(), has_digit_rule(), has_letter_rule()])
    with pytest.raises(InvalidPasswordException):
        validator.validate(user)

def test_password_missing_digit():
    user = User("test", "abcdefgh")
    validator = UserValidator([min_length_rule(), has_digit_rule(), has_letter_rule()])
    with pytest.raises(InvalidPasswordException):
        validator.validate(user)
"""