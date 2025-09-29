from django.shortcuts import render

# Create your views here.
from .forms import InputForm
import math

def calculator_view(request):
    """
    Main calculator view with conditional logic
    """
    result = None
    error = None
    steps = []

    if request.method == 'POST':
        form = InputForm(request.POST)

        if form.is_valid():
            try:
                # Get values from form
                a = form.cleaned_data['a']
                b = form.cleaned_data['b']
                c = form.cleaned_data['c']

                # Store original values
                original_a = a
                original_b = b
                original_c = c

                # Conditional Logic Checks

                # Check 1: If a is less than 1
                if a < 1:
                    error = f"Value A ({a}) is too small. A must be greater than or equal to 1."
                    return render(request, 'calculator/result.html', {
                        'form': form,
                        'error': error
                    })

                # Check 2: If b is equal to 0
                if b == 0:
                    steps.append("Note: B is equal to 0, so it will not affect the final result.")

                # Check 3: If c is negative
                if c < 0:
                    error = f"Value C ({c}) is negative. C must be greater than or equal to 0 for this calculation."
                    return render(request, 'calculator/result.html', {
                        'form': form,
                        'error': error
                    })

                # Calculation: c^3
                c_cubed = c ** 3
                steps.append(f"Step 1: C³ = {c}³ = {c_cubed:.2f}")

                # Conditional calculation based on c^3
                if c_cubed > 1000:
                    # Multiply square root of c^3 by 10
                    sqrt_c_cubed = math.sqrt(c_cubed)
                    intermediate_result = sqrt_c_cubed * 10
                    steps.append(f"Step 2: C³ ({c_cubed:.2f}) > 1000, so √(C³) × 10")
                    steps.append(f"Step 3: √({c_cubed:.2f}) = {sqrt_c_cubed:.2f}")
                    steps.append(f"Step 4: {sqrt_c_cubed:.2f} × 10 = {intermediate_result:.2f}")
                else:
                    # Divide square root by a
                    sqrt_c_cubed = math.sqrt(c_cubed)
                    intermediate_result = sqrt_c_cubed / a
                    steps.append(f"Step 2: C³ ({c_cubed:.2f}) ≤ 1000, so √(C³) ÷ A")
                    steps.append(f"Step 3: √({c_cubed:.2f}) = {sqrt_c_cubed:.2f}")
                    steps.append(f"Step 4: {sqrt_c_cubed:.2f} ÷ {a} = {intermediate_result:.2f}")

                # Add b to final result
                result = intermediate_result + b
                steps.append(f"Step 5: {intermediate_result:.2f} + {b} = {result:.2f}")

                # Return results
                return render(request, 'calculator/result.html', {
                    'form': form,
                    'result': result,
                    'steps': steps,
                    'a': original_a,
                    'b': original_b,
                    'c': original_c
                })

            except ValueError as e:
                error = f"Invalid input: {str(e)}"
            except Exception as e:
                error = f"Unexpected error: {str(e)}"
    else:
        form = InputForm()

    return render(request, 'calculator/result.html', {
        'form': form,
        'result': result,
        'error': error
    })
