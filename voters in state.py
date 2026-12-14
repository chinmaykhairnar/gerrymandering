import numpy as np

def simulate_state(n_voters, p_party_a):
    """
    Simulates the election results for a single state.
    
    Args:
        n_voters (int): Number of voters in the state (N).
        p_party_a (float): Probability a voter chooses Party A (p).
        
    Returns:
        dict: A summary of the election results.
    """
    # Generate the number of votes for Party A using the binomial distribution
    votes_a = np.random.binomial(n_voters, p_party_a)
    votes_b = n_voters - votes_a
    
    # Determine the winner of the single seat
    if votes_a > votes_b:
        winner = "Party A"
    elif votes_b > votes_a:
        winner = "Party B"
    else:
        winner = "Tie" # Only possible if N is even
        
    return {
        "voters": n_voters,
        "party_a_votes": int(votes_a),
        "party_b_votes": int(votes_b),
        "winner": winner,
        "margin": int(abs(votes_a - votes_b))
    }

# Example usage:
N = 100000  # Number of voters
p = 0.52    # 52% chance to vote for Party A
result = simulate_state(N, p)

print(f"Results for the state:")
print(f"- Party A: {result['party_a_votes']}")
print(f"- Party B: {result['party_b_votes']}")
print(f"- Winner:  {result['winner']}")