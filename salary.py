class Salary:
   def __init__(self,basicsalary,allowances):
        self.basicsalary = basicsalary
        self.allowances = allowances 
        
   def calculate_net_salary (self):
       self.netsalary=self.basicsalary+self.allowances
       return self.netsalary
        
          
basicsalary=input ("enter basic salary")
if basicsalary.replace(".","").isdigit:
    basicsalary=float(basicsalary)
allowances=input("enter allowences")
if allowances.isdigit:
    allowances=float(allowances)

Salary_1=Salary(basicsalary,allowances)
print(Salary_1.calculate_net_salary())
Salary_2=Salary(32000.00,2000)
print(Salary_2.calculate_net_salary())





  