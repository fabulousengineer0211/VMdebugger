"""
Math Solver Agent - Attempts to solve a tricky algebra problem
This agent will likely make an error, and we'll trace WHERE and WHY!
"""

import agent_debugger_auto as ad
import requests

def call_ollama(prompt, model="llama3.2"):
    """Call Ollama API"""
    response = requests.post(
        'http://localhost:11434/api/generate',
        json={"model": model, "prompt": prompt, "stream": False},
        timeout=90
    )
    if response.status_code == 200:
        return response.json()['response']
    else:
        raise Exception(f"Ollama API error: {response.status_code}")


def verify_solution(proposed_x, correct_x):
    """Verify if the solution is correct"""
    if abs(proposed_x - correct_x) > 0.5:
        raise ValueError(
            f"Solution is INCORRECT!\n"
            f"Your answer: x = {proposed_x}\n"
            f"Correct answer: x = {correct_x}\n"
            f"The model made an error in its calculations."
        )
    return True


def math_solver_agent():
    """
    Agent tries to solve: (2x - 3)(x + 5) = 2x² + 7x - 15
    Simplify and solve for x.
    
    Correct answer: x can be any value (identity equation, infinitely many solutions)
    But the model might try to solve it as a regular equation!
    """
    
    problem = "Solve the equation: (2x - 3)(x + 5) = 2x² + 7x - 15"
    
    print("=" * 70)
    print("MATH SOLVER AGENT - Algebra Problem")
    print("=" * 70)
    print(f"\nProblem: {problem}\n")
    print("=" * 70)
    print()
    
    ad.start_trace("Math Problem: Algebra Equation")
    
    try:
        # STEP 1: Understand the problem
        print("[Step 1/4] Understanding the problem...")
        understand_prompt = f"""Problem: {problem}

Explain in your own words:
1. What type of equation is this?
2. What is the first step to solve it?
3. What approach will you use?

Be clear and specific."""

        understanding = call_ollama(understand_prompt)
        print(f"\nModel says:\n{understanding}\n")
        print("-" * 70)
        
        ad.log_step(
            name="Understand problem",
            reasoning=understanding,
            status="success"
        )
        
        # STEP 2: Expand and simplify
        print("\n[Step 2/4] Expanding the left side...")
        expand_prompt = """Expand the left side of the equation:
(2x - 3)(x + 5)

Show your work step by step. Explain WHAT you're doing and WHY at each step."""

        expansion = call_ollama(expand_prompt)
        print(f"\nModel's expansion:\n{expansion}\n")
        print("-" * 70)
        
        ad.log_step(
            name="Expand left side",
            reasoning=expansion,
            status="success"
        )
        
        # STEP 3: Set up equation and solve
        print("\n[Step 3/4] Setting up and solving...")
        solve_prompt = """Now we have:
Left side: (2x - 3)(x + 5) expanded
Right side: 2x² + 7x - 15

Compare both sides and solve for x.
Explain your reasoning: What do you notice? What should you do next?"""

        solution = call_ollama(solve_prompt)
        print(f"\nModel's solution process:\n{solution}\n")
        print("-" * 70)
        
        ad.log_step(
            name="Solve equation",
            reasoning=solution,
            status="success"
        )
        
        # STEP 4: Get final answer
        print("\n[Step 4/4] Getting final answer...")
        answer_prompt = """Based on your work, what is the value of x?

Give me your final answer. If there are multiple solutions, list them.
If there are infinitely many solutions, say so.
Just give the answer clearly."""

        final_answer = call_ollama(answer_prompt)
        print(f"\nModel's final answer:\n{final_answer}\n")
        print("-" * 70)
        
        ad.log_step(
            name="State final answer",
            reasoning=f"Model's conclusion: {final_answer}",
            status="success"
        )
        
        # Verification - check if model recognized it's an identity
        print("\n[Verification] Checking answer...")
        if "infinitely many" in final_answer.lower() or "identity" in final_answer.lower() or "all values" in final_answer.lower():
            print("[OK] Correct! This is an identity equation.\n")
            proposed_solution = "identity"
        else:
            # Model thinks there's a specific solution - this is wrong!
            print("[FAIL] Model tried to find a specific value for x!")
            print("But this is actually an identity equation (true for all x).\n")
            proposed_solution = "specific_value"
            
        # Force verification step to catch the error
        with ad.step("Verify solution", "Checking if the model correctly identified the equation type"):
            if proposed_solution != "identity":
                raise ValueError(
                    f"The model failed to recognize this is an IDENTITY equation!\n"
                    f"Correct: The equation is true for ALL values of x (infinitely many solutions).\n"
                    f"Model's error: Tried to find a specific solution instead of recognizing both sides are identical."
                )
            print("[OK] Solution verified!\n")
        
        print("=" * 70)
        print("SUCCESS! Problem solved correctly!")
        print("=" * 70)
        
    except ValueError as e:
        print(f"\n[ERROR] {e}\n")
        print("=" * 70)
        
    except Exception as e:
        print(f"\n[ERROR] Unexpected error: {e}\n")
        
    finally:
        trace_file = ad.end_trace()
        
        print("\n" + "=" * 70)
        print("TRACE SAVED!")
        print(f"File: {trace_file}")
        print("=" * 70)
        print("\nOpen the viewer to see:")
        print("  - WHERE the model's reasoning went wrong")
        print("  - WHAT the model was thinking at each step")
        print("  - WHY the solution failed (if it did)")
        print("=" * 70)


if __name__ == "__main__":
    math_solver_agent()
