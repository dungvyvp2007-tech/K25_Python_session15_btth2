atm_vault_balance = 50000000
user_account_balance = 10000000

def display_balances():
    global atm_vault_balance, user_account_balance
    print('--- SỐ DƯ TÀI KHOẢN ---')
    print(f'Tài khoản của bạn: {user_account_balance:,} VND')
    print(f'(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND')

def deposit_money():
    global atm_vault_balance, user_account_balance
    while True:
        try:
            amount = int(input('Nhập số tiền muốn nạp: '))
            if amount <= 0:
                print('Vui lòng nhập số lớn hơn 0!')
                continue 
            break
        except ValueError:
            print('Vui lòng nhập số nguyên!')
            
    user_account_balance += amount
    atm_vault_balance += amount 
    print(f'Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND')

def check_withdrawal_rules(amount):
    fee = 1100
    total_deduction = fee + amount
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    elif amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
    else:
        return "OK"
    
def execute_withdrawal(total_deduction, amount_to_dispense):
    global atm_vault_balance, user_account_balance
    fee = 1100 
    
    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense
    
    print('Giao dịch đang xử lý...')
    print(f'Phí giao dịch: {fee:,} VND')
    print(f'Bạn đã rút thành công {amount_to_dispense:,} VND.')
    print(f'Số dư tài khoản còn lại: {user_account_balance:,} VND.')
    
while True:
    print("""\n============= SMART ATM =============
1. Xem số dư
2. Nạp tiền
3. Rút tiền
4. Kết thúc giao dịch
=====================================""")
    
    choice = input('Vui lòng chọn giao dịch (1-4): ')
    print()

    if choice == "1":
        display_balances()
    elif choice == "2":
        deposit_money()
    elif choice == "3":
        print('--- RÚT TIỀN ---')
        while True:
            try:
                amount = int(input('Nhập số tiền cần rút: '))
                if amount <= 0:
                    print('Vui lòng nhập số lớn hơn 0!')
                    continue 
                break
            except ValueError:
                print('Vui lòng nhập số nguyên!')
        
        status = check_withdrawal_rules(amount)
        if status == "INSUFFICIENT_FUNDS":
            print('Giao dịch thất bại: Tài khoản không đủ số dư.')
        elif status == "ATM_OUT_OF_CASH":
            print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
        elif status == "OK":
            fee = 1100
            total_deduction = amount + fee
            execute_withdrawal(total_deduction, amount)
    elif choice == "4":
        print('Kết thúc giao dịch...')
        break
    else:
        print('Vui lòng nhập 1-4 !')