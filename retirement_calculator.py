def calculate_retirement_savings(current_age, retirement_age, life_expectancy, monthly_expense, annual_return=0.02, inflation_rate=0.015):
    """
    計算退休時所需存款金額
    
    Args:
        current_age (int): 目前年齡
        retirement_age (int): 預計退休年齡  
        life_expectancy (int): 預期壽命
        monthly_expense (float): 退休後每月花費
        
    Returns:
        int: 退休時所需存款金額
    """
    # 參數驗證
    if monthly_expense <= 0:
        raise ValueError('每月花費必須大於0')
    if retirement_age <= current_age:
        raise ValueError('退休年齡必須大於目前年齡')
    if life_expectancy <= retirement_age:
        raise ValueError('預期壽命必須大於退休年齡')
    if annual_return < 0 or inflation_rate < 0:
        raise ValueError('報酬率和通膨率不能為負數')
    
    # 計算退休年數
    retirement_years = life_expectancy - retirement_age
    
    # 計算實質報酬率 (扣除通膨影響)
    # 注意：使用「實質報酬率」折現時，支出需以「今天幣值」表示（不再另外以通膨率成長），
    # 否則會把通膨影響重複計入，導致所需存款被高估。
    real_return_rate = (1 + annual_return) / (1 + inflation_rate) - 1
    
    # 第一年年度生活費
    annual_expense = monthly_expense * 12
    
    # 使用年金現值公式計算所需存款 (考慮退休後資產持續增值)
    if real_return_rate == 0:
        # 當實質報酬率為0時，直接乘以年數
        total_savings_needed = annual_expense * retirement_years
    else:
        # 年金現值公式: PV = PMT × [1 - (1 + r)^(-n)] / r
        total_savings_needed = annual_expense * (1 - (1 + real_return_rate) ** (-retirement_years)) / real_return_rate
    
    return int(total_savings_needed)


def calculate_comprehensive_retirement_plan(current_age, retirement_age, life_expectancy, 
                                          monthly_expense, current_savings=0, 
                                          annual_return=0.02, inflation_rate=0.015):
    """
    完整的退休規劃計算
    
    Args:
        current_age (int): 目前年齡
        retirement_age (int): 預計退休年齡  
        life_expectancy (int): 預期壽命
        monthly_expense (float): 退休後每月花費
        current_savings (float): 目前已有資金
        annual_return (float): 年報酬率
        inflation_rate (float): 通膨率
        
    Returns:
        dict: 完整的計算結果
    """
    # 參數驗證
    if monthly_expense <= 0:
        raise ValueError('每月花費必須大於0')
    if retirement_age <= current_age:
        raise ValueError('退休年齡必須大於目前年齡')
    if life_expectancy <= retirement_age:
        raise ValueError('預期壽命必須大於退休年齡')
    
    # 計算退休所需總存款
    total_savings_needed = calculate_retirement_savings(
        current_age, retirement_age, life_expectancy, monthly_expense, annual_return, inflation_rate
    )
    
    # 計算時間相關數據
    years_to_retirement = retirement_age - current_age
    retirement_years = life_expectancy - retirement_age
    
    # 計算目前資金在退休時的價值
    future_value_current_savings = current_savings * ((1 + annual_return) ** years_to_retirement)
    
    # 計算還需要存的金額
    remaining_needed = max(0, total_savings_needed - future_value_current_savings)
    
    # 計算每月應存金額 (考慮複利)
    if years_to_retirement > 0 and remaining_needed > 0:
        monthly_return = annual_return / 12
        total_months = years_to_retirement * 12
        if monthly_return > 0:
            # 年金現值公式
            monthly_savings_needed = remaining_needed * monthly_return / ((1 + monthly_return) ** total_months - 1)
        else:
            monthly_savings_needed = remaining_needed / total_months
    else:
        monthly_savings_needed = 0
    
    # 計算實質報酬率
    real_return_rate = (1 + annual_return) / (1 + inflation_rate) - 1
    
    return {
        'monthly_expense': monthly_expense,
        'current_savings': current_savings,
        'savings_needed': total_savings_needed,
        'monthly_savings_needed': int(monthly_savings_needed),
        'savings_needed_formatted': format_currency(total_savings_needed),
        'retirement_years': retirement_years,
        'years_to_retirement': years_to_retirement,
        'real_return_rate': real_return_rate
    }


def calculate_batch_retirement_data(current_age, retirement_age, life_expectancy,
                                  current_savings=0,
                                  annual_return=0.02, inflation_rate=0.015):
    """
    批次計算常用花費區間的退休存款需求
    
    Returns:
        dict: 各花費級距的計算結果
    """
    expense_range = range(10000, 105000, 5000)
    results = {}
    
    for expense in expense_range:
        plan = calculate_comprehensive_retirement_plan(
            current_age=current_age,
            retirement_age=retirement_age,
            life_expectancy=life_expectancy,
            monthly_expense=expense,
            current_savings=current_savings,
            annual_return=annual_return,
            inflation_rate=inflation_rate,
        )
        results[expense] = {
            'savings_needed': plan['savings_needed'],
            'monthly_savings_needed': plan['monthly_savings_needed'],
            'savings_formatted': plan['savings_needed_formatted'],
        }
    
    return results


def format_currency(amount):
    """格式化金額顯示"""
    return f"NT$ {amount:,}"


# 測試案例
if __name__ == "__main__":
    # 共同參數
    current_age = 30
    retirement_age = 65
    life_expectancy = 85
    
    print("=== 退休所需存款試算系統 ===\n")
    print(f"目前年齡: {current_age} 歲")
    print(f"預計退休年齡: {retirement_age} 歲") 
    print(f"預期壽命: {life_expectancy} 歲")
    print(f"退休年數: {life_expectancy - retirement_age} 年")
    print(f"投資報酬率: 2% | 通膨率: 1.5%\n")
    
    # 測試案例 1: 每月花費 30,000
    monthly_expense_1 = 30000
    savings_1 = calculate_retirement_savings(current_age, retirement_age, life_expectancy, monthly_expense_1)
    
    # 測試完整計算功能
    result = calculate_comprehensive_retirement_plan(
        current_age, retirement_age, life_expectancy, 30000, 500000
    )
    
    print(f"【完整計算測試】")
    print(f"每月花費: {format_currency(result['monthly_expense'])}")
    print(f"目前資金: {format_currency(result['current_savings'])}")
    print(f"退休所需存款: {result['savings_needed_formatted']}")
    print(f"每月應存金額: {format_currency(result['monthly_savings_needed'])}")
    print(f"實質報酬率: {result['real_return_rate']*100:.2f}%")
