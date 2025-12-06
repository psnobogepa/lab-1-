from flask import Flask, render_template, request, jsonify
from functions import factorial, sum_even_numbers

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate_factorial', methods=['POST'])
def calculate_factorial():
    try:
        data = request.get_json()
        n = int(data['number'])
        
        if n < 0:
            return jsonify({'error': 'Факторіал не визначений для від\'ємних чисел'}), 400
        
        result = factorial(n)
        return jsonify({'result': result})
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': 'Помилка обчислення'}), 500

@app.route('/calculate_sum_even', methods=['POST'])
def calculate_sum_even():
    try:
        data = request.get_json()
        numbers_str = data['numbers']
        
        # Перетворюємо рядок в список чисел
        numbers = [int(x.strip()) for x in numbers_str.split(',') if x.strip()]
        
        result = sum_even_numbers(numbers)
        return jsonify({'result': result, 'numbers': numbers})
    except ValueError:
        return jsonify({'error': 'Будь ласка, введіть числа через кому'}), 400
    except Exception as e:
        return jsonify({'error': 'Помилка обчислення'}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)

