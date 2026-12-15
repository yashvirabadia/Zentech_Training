from datetime import datetime
from . import Data

class Loan:

    rate = 0.07
    loan_id = 1

    def __init__(self, account_number, amount, time):

        self.id = Loan.loan_id
        Loan.loan_id += 1

        self.account_number = account_number
        self.amount = amount
        self.time = time
        self.emi = self.calc_emi(amount, time)
        self.total_amount = round(self.emi * time, 2)
        self.remaining_amount = self.total_amount
        self.paid_installments = 0
        self.date = datetime.now()
        self.status = "active"

        if account_number not in Data.loans:
            Data.loans[account_number] = []
        Data.loans[account_number].append(self)

    @classmethod
    def calc_emi(cls, amount, time):
        monthly_r = cls.rate/12

        if monthly_r == 0:
            return round(amount/time, 2)

        emi = (amount*monthly_r*(1+monthly_r)**time) / ((1+monthly_r)**time-1)

        return round(emi, 2)

