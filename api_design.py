from retirement_calculator import calculate_comprehensive_retirement_plan, calculate_batch_retirement_data
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # 允許前端跨域請求

def error_response(message, status_code=400):
    return jsonify({'success': False, 'error': message}), status_code

@app.route('/api/calculate', methods=['POST'])
def api_calculate_retirement():
    """
    API端點：計算退休所需存款
    
    前端滑竿調整時即時呼叫此API
    """
    try:
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return error_response('請提供 JSON 物件', 400)
        
        # 取得參數
        params = {
            'current_age': data.get('current_age', 30),
            'retirement_age': data.get('retirement_age', 65),
            'life_expectancy': data.get('life_expectancy', 85),
            'monthly_expense': data.get('monthly_expense', 30000),
            'current_savings': data.get('current_savings', 0),
            'annual_return': data.get('annual_return', 0.02),
            'inflation_rate': data.get('inflation_rate', 0.015)
        }
        
        # 呼叫計算函數（包含參數驗證）
        result = calculate_comprehensive_retirement_plan(**params)
        
        return jsonify({
            'success': True,
            'data': result
        })
        
    except ValueError as e:
        return error_response(str(e), 400)
    except Exception as e:
        return error_response(f'計算錯誤: {str(e)}', 500)

@app.route('/api/batch_calculate', methods=['POST'])
def api_batch_calculate():
    """
    批次計算：為滑竿提供預計算數據
    
    前端載入時一次取得多個花費級距的結果，
    滑竿移動時直接從快取中取值，提升響應速度
    """
    try:
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return error_response('請提供 JSON 物件', 400)
        
        current_age = data.get('current_age', 30)
        retirement_age = data.get('retirement_age', 65)
        life_expectancy = data.get('life_expectancy', 85)
        current_savings = data.get('current_savings', 0)
        annual_return = data.get('annual_return', 0.02)
        inflation_rate = data.get('inflation_rate', 0.015)
        
        # 呼叫批次計算函數
        results = calculate_batch_retirement_data(
            current_age=current_age,
            retirement_age=retirement_age,
            life_expectancy=life_expectancy,
            current_savings=current_savings,
            annual_return=annual_return,
            inflation_rate=inflation_rate,
        )
        
        return jsonify({
            'success': True,
            'data': results
        })
        
    except Exception as e:
        return error_response(f'批次計算錯誤: {str(e)}', 500)

if __name__ == '__main__':
    print("退休試算 API 服務啟動中...")
    print("即時計算端點: POST /api/calculate")
    print("批次計算端點: POST /api/batch_calculate")
    app.run(debug=True, host='0.0.0.0', port=5001)
