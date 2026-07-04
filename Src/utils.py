"""
Common utility function.
"""
def display_table(results):

    print("-"*80)

    print(f"{'Word':20}{'Meaning'}")

    print("-"*80)


    for word, meaning in results.items():

        print(f"{word:20}{meaning}")

