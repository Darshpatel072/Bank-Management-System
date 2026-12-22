import json
import random
from pathlib import Path


class Bank:
    database = Path(__file__).parent / "data.json"
    data = []

    @classmethod
    def load_data(cls):
        if not cls.database.exists():
            cls.data = []
            cls.save_data()
            return

        try:
            with open(cls.database, "r") as fs:
                loaded_data = json.load(fs)

            cls.data = loaded_data if isinstance(loaded_data, list) else []

        except (json.JSONDecodeError, OSError):
            cls.data = []

    @classmethod
    def __update(cls):
        cls.database.parent.mkdir(parents=True, exist_ok=True)

        temp_file = cls.database.with_suffix(".tmp")

        with open(temp_file, "w") as fs:
            json.dump(cls.data, fs, indent=4)

        temp_file.replace(cls.database)

    @classmethod
    def save_data(cls):
        cls.__update()

    @classmethod
    def __accountgenerate(cls):
        while True:
            account_id = random.randint(10000000, 999999999)

            if not any(
                str(account["accountNo."]) == str(account_id)
                for account in cls.data
            ):
                return account_id

    @classmethod
    def find_account(cls, accnumber, pin):
        return next(
            (
                account for account in cls.data
                if str(account["accountNo."]) == str(accnumber)
                and str(account["pin"]) == str(pin)
            ),
            None
        )

    def Createaccount(self, name, age, email, pin):

        if not name.strip():
            return False, "Please enter your name."

        if age < 18:
            return False, "You must be at least 18 years old."

        if not email.strip() or "@" not in email:
            return False, "Please enter a valid email."

        if not pin.isdigit() or len(pin) != 4:
            return False, "PIN must contain exactly 4 digits."

        if any(
            account["email"].lower() == email.strip().lower()
            for account in Bank.data
        ):
            return False, "This email is already registered."

        info = {
            "name": name.strip(),
            "age": age,
            "email": email.strip(),
            "pin": pin,
            "accountNo.": Bank.__accountgenerate(),
            "balance": 0
        }

        Bank.data.append(info)
        Bank.__update()

        return True, info

    def depositmoney(self, userdata, amount):

        if amount <= 0 or amount > 10000:
            return False, "Deposit amount must be between ₹1 and ₹10,000."

        userdata["balance"] += amount
        Bank.__update()

        return True, "Money deposited successfully."

    def withdrawmoney(self, userdata, amount):

        if amount <= 0:
            return False, "Please enter a valid withdrawal amount."

        if userdata["balance"] < amount:
            return False, "Insufficient account balance."

        userdata["balance"] -= amount
        Bank.__update()

        return True, "Money withdrawn successfully."

    def showdetails(self, userdata):
        return userdata

    def updatedetails(self, userdata, name, email, pin):

        if not name.strip():
            return False, "Name cannot be empty."

        if not email.strip() or "@" not in email:
            return False, "Please enter a valid email."

        if pin and (not pin.isdigit() or len(pin) != 4):
            return False, "New PIN must contain exactly 4 digits."

        if any(
            account is not userdata
            and account["email"].lower() == email.strip().lower()
            for account in Bank.data
        ):
            return False, "This email is already registered."

        userdata["name"] = name.strip()
        userdata["email"] = email.strip()

        if pin:
            userdata["pin"] = pin

        Bank.__update()

        return True, "Account updated successfully."

    def Delete(self, userdata):

        if userdata not in Bank.data:
            return False

        Bank.data.remove(userdata)
        Bank.__update()

        return True


Bank.load_data()
