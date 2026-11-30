# Calculator V1 execution observation

Initial student screenshot showed two LLM calls with expression 25*4, independent Decimal result 100 and display_verified false. Windows Calculator history/display instead showed 5 × 4 = 20. This is a GUI execution failure, despite correct tool selection and arithmetic. First digit apparently missed; exact cause unverified. V2 avoids relaunching an existing Calculator, allows longer focus/clear/typing delays, verifies the first operand through clipboard copy, then verifies actual result against Decimal. Clipboard text is restored, but other clipboard formats may be lost. English Standard mode required. Windows retest pending.

Source: student-provided actual screenshot of Calculator and PowerShell. Repository screenshot filename and nonzero size verified; exact byte identity not verified. Preserve as `screenshots/01-calculator-v1-failure.png`.
