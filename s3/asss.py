from tabulate import tabulate

head =['disp','vel','acc']
print(tabulate([[1,2,3],[4,5,6],[7,8,9]], headers=head, tablefmt='grid'))