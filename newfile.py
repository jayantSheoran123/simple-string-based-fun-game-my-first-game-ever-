print('this is a fun game in whick you will have to guess a number from 1 to 5')
x = ''
species = int(input('what species do you want to become in your next life? Choose a number from 1 to 5: '))

if species == 1:
    x = 'human'
elif species == 2:
    x = 'donkey'
elif species == 3:
    x = 'lion'
elif species == 4:
    x = 'Lion tailed macaque'
elif species == 5:
    x = 'hen'
else:
    print('sorry, you did not choose a valid number')
    
y = ''
gender = int(input('choose your gender in next life: 1, 2: '))

if gender == 1:
    y = 'male'
elif gender == 2:
    y = 'female'
else:
    print('you did not choose a valid nymber')
    
print('In your next life you will be a ', y, x )