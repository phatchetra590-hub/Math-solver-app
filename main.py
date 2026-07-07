"""
Math Solver App - Main Application
A comprehensive mobile math solver with step-by-step solutions
"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.uix.spinner import Spinner
from kivy.uix.popup import Popup
from kivy.uix.image import Image
from kivy.garden.matplotlib.backend_kivyagg import FigureCanvasKivyAgg
from kivy.core.window import Window
import sympy as sp
from sympy import symbols, solve, diff, integrate, sqrt, sin, cos, tan, log, exp, simplify
from sympy.parsing.sympy_parser import parse_expr
import matplotlib.pyplot as plt
import numpy as np

Window.size = (400, 800)


class MathSolverApp(App):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.x = symbols('x')
        self.y = symbols('y')
        
    def build(self):
        main_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Title
        title = Label(
            text='[b]Math Solver[/b]',
            size_hint_y=0.1,
            font_size='24sp',
            markup=True,
            color=(0.2, 0.6, 1, 1)
        )
        main_layout.add_widget(title)
        
        # Problem Type Selection
        problem_layout = BoxLayout(size_hint_y=0.08, spacing=10)
        problem_layout.add_widget(Label(text='Problem Type:', size_hint_x=0.3))
        self.problem_spinner = Spinner(
            text='Arithmetic',
            values=('Arithmetic', 'Algebra', 'Calculus', 'Graphing'),
            size_hint_x=0.7
        )
        problem_layout.add_widget(self.problem_spinner)
        main_layout.add_widget(problem_layout)
        
        # Input Section
        input_layout = BoxLayout(orientation='vertical', size_hint_y=0.15, spacing=5)
        input_layout.add_widget(Label(text='Enter Problem:', size_hint_y=0.3))
        
        self.input_field = TextInput(
            hint_text='e.g., 2+2, 2*x+3=7, diff(x**2), int(x)',
            multiline=False,
            size_hint_y=0.7
        )
        input_layout.add_widget(self.input_field)
        main_layout.add_widget(input_layout)
        
        # Button Layout
        button_layout = BoxLayout(size_hint_y=0.1, spacing=10)
        solve_btn = Button(text='Solve', background_color=(0.2, 0.8, 0.2, 1))
        solve_btn.bind(on_press=self.solve_problem)
        button_layout.add_widget(solve_btn)
        
        clear_btn = Button(text='Clear', background_color=(0.8, 0.2, 0.2, 1))
        clear_btn.bind(on_press=self.clear_fields)
        button_layout.add_widget(clear_btn)
        main_layout.add_widget(button_layout)
        
        # Results Section
        results_label = Label(
            text='Results:',
            size_hint_y=0.08,
            font_size='16sp',
            bold=True
        )
        main_layout.add_widget(results_label)
        
        # Scrollable Results
        scroll = ScrollView(size_hint_y=0.59)
        self.results_label = Label(
            text='Enter a problem and click Solve',
            size_hint_y=None,
            markup=True,
            text_size=(350, None)
        )
        self.results_label.bind(texture_size=self.results_label.setter('size'))
        scroll.add_widget(self.results_label)
        main_layout.add_widget(scroll)
        
        return main_layout
    
    def solve_problem(self, instance):
        problem = self.input_field.text.strip()
        problem_type = self.problem_spinner.text
        
        if not problem:
            self.results_label.text = '[color=ff0000]Please enter a problem![/color]'
            return
        
        try:
            if problem_type == 'Arithmetic':
                self.solve_arithmetic(problem)
            elif problem_type == 'Algebra':
                self.solve_algebra(problem)
            elif problem_type == 'Calculus':
                self.solve_calculus(problem)
            elif problem_type == 'Graphing':
                self.solve_graphing(problem)
        except Exception as e:
            self.results_label.text = f'[color=ff0000]Error: {str(e)}[/color]'
    
    def solve_arithmetic(self, problem):
        """Solve basic arithmetic problems"""
        try:
            result = eval(problem)
            self.results_label.text = (
                f'[b]Arithmetic Problem[/b]\n\n'
                f'[b]Input:[/b] {problem}\n\n'
                f'[b]Result:[/b] {result}\n\n'
                f'[b]Step-by-step:[/b]\n'
                f'Evaluating: {problem}\n'
                f'= {result}'
            )
        except Exception as e:
            self.results_label.text = f'[color=ff0000]Invalid arithmetic expression: {str(e)}[/color]'
    
    def solve_algebra(self, problem):
        """Solve algebra problems"""
        try:
            if '=' in problem:
                left, right = problem.split('=')
                equation = parse_expr(left) - parse_expr(right)
                solutions = solve(equation, self.x)
                
                self.results_label.text = (
                    f'[b]Algebra Problem[/b]\n\n'
                    f'[b]Equation:[/b] {problem}\n\n'
                    f'[b]Solutions:[/b]\n'
                    f'{solutions}\n\n'
                    f'[b]Verification:[/b]\n'
                    f'{self.verify_solutions(left + "=" + right, solutions)}'
                )
            else:
                expression = parse_expr(problem)
                simplified = simplify(expression)
                self.results_label.text = (
                    f'[b]Algebra Problem[/b]\n\n'
                    f'[b]Expression:[/b] {problem}\n\n'
                    f'[b]Simplified:[/b] {simplified}'
                )
        except Exception as e:
            self.results_label.text = f'[color=ff0000]Invalid algebra problem: {str(e)}[/color]'
    
    def solve_calculus(self, problem):
        """Solve calculus problems"""
        try:
            if problem.startswith('diff'):
                # Parse derivative
                expr_str = problem[5:-1]
                expression = parse_expr(expr_str)
                derivative = diff(expression, self.x)
                
                self.results_label.text = (
                    f'[b]Calculus - Derivative[/b]\n\n'
                    f'[b]Function:[/b] f(x) = {expression}\n\n'
                    f'[b]Derivative:[/b] f\'(x) = {derivative}\n\n'
                    f'[b]Simplified:[/b] {simplify(derivative)}'
                )
            elif problem.startswith('int'):
                # Parse integral
                expr_str = problem[4:-1]
                expression = parse_expr(expr_str)
                integral = integrate(expression, self.x)
                
                self.results_label.text = (
                    f'[b]Calculus - Integral[/b]\n\n'
                    f'[b]Function:[/b] f(x) = {expression}\n\n'
                    f'[b]Integral:[/b] ∫f(x)dx = {integral} + C\n\n'
                    f'[b]Simplified:[/b] {simplify(integral)} + C'
                )
            else:
                self.results_label.text = '[color=ff0000]Use diff(...) for derivatives or int(...) for integrals[/color]'
        except Exception as e:
            self.results_label.text = f'[color=ff0000]Invalid calculus problem: {str(e)}[/color]'
    
    def solve_graphing(self, problem):
        """Generate graph for function"""
        try:
            expression = parse_expr(problem)
            x_vals = np.linspace(-10, 10, 1000)
            y_func = sp.lambdify(self.x, expression, 'numpy')
            y_vals = y_func(x_vals)
            
            plt.figure(figsize=(4, 4))
            plt.plot(x_vals, y_vals, 'b-', linewidth=2)
            plt.grid(True, alpha=0.3)
            plt.xlabel('x')
            plt.ylabel('y')
            plt.title(f'Graph of y = {problem}')
            plt.tight_layout()
            
            # Create popup with graph
            content = BoxLayout(orientation='vertical')
            canvas = FigureCanvasKivyAgg(plt.gcf())
            content.add_widget(canvas)
            
            close_btn = Button(text='Close', size_hint_y=0.1)
            content.add_widget(close_btn)
            
            popup = Popup(
                title=f'Graph: y = {problem}',
                content=content,
                size_hint=(0.9, 0.9)
            )
            close_btn.bind(on_press=popup.dismiss)
            popup.open()
            
            self.results_label.text = f'[b]Graph Generated[/b]\n\nFunction: y = {problem}'
            plt.close()
        except Exception as e:
            self.results_label.text = f'[color=ff0000]Cannot graph this function: {str(e)}[/color]'
    
    def verify_solutions(self, equation, solutions):
        """Verify solutions by substituting back"""
        try:
            left, right = equation.split('=')
            verification = []
            for sol in solutions:
                left_val = parse_expr(left).subs(self.x, sol)
                right_val = parse_expr(right).subs(self.x, sol)
                verification.append(f'x = {sol}: {left_val} = {right_val}')
            return '\n'.join(verification)
        except:
            return 'Verification not available'
    
    def clear_fields(self, instance):
        """Clear input and results"""
        self.input_field.text = ''
        self.results_label.text = 'Enter a problem and click Solve'


if __name__ == '__main__':
    MathSolverApp().run()
