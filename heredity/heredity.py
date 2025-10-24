import csv
import itertools
import sys

PROBS = {

    # Unconditional probabilities for having gene
    "gene": {
        2: 0.01,
        1: 0.03,
        0: 0.96
    },

    "trait": {

        # Probability of trait given two copies of gene
        2: {
            True: 0.65,
            False: 0.35
        },

        # Probability of trait given one copy of gene
        1: {
            True: 0.56,
            False: 0.44
        },

        # Probability of trait given no gene
        0: {
            True: 0.01,
            False: 0.99
        }
    },

    # Mutation probability
    "mutation": 0.01
}


def main():

    # Check for proper usage
    if len(sys.argv) != 2:
        sys.exit("Usage: python heredity.py data.csv")
    people = load_data(sys.argv[1])

    # Keep track of gene and trait probabilities for each p
    probabilities = {
        p: {
            "gene": {
                2: 0,
                1: 0,
                0: 0
            },
            "trait": {
                True: 0,
                False: 0
            }
        }
        for p in people
    }

    # Loop over all sets of people who might have the trait
    names = set(people)
    for have_trait in powerset(names):

        # Check if current set of people violates known information
        fails_evidence = any(
            (people[p]["trait"] is not None and
             people[p]["trait"] != (p in have_trait))
            for p in names
        )
        if fails_evidence:
            continue

        # Loop over all sets of people who might have the gene
        for one_gene in powerset(names):
            for two_gene in powerset(names - one_gene):

                # Update probabilities with new joint probability
                p = joint_probability(people, one_gene, two_gene, have_trait)
                update(probabilities, one_gene, two_gene, have_trait, p)

    # Ensure probabilities sum to 1
    normalize(probabilities)

    # Print results
    for p in people:
        print(f"{p}:")
        for field in probabilities[p]:
            print(f"  {field.capitalize()}:")
            for value in probabilities[p][field]:
                p = probabilities[p][field][value]
                print(f"    {value}: {p:.4f}")


def load_data(filename):
    """
    Load gene and trait data from a file into a dictionary.
    File assumed to be a CSV containing fields name, mother, father, trait.
    mother, father must both be blank, or both be valid names in the CSV.
    trait should be 0 or 1 if trait is known, blank otherwise.
    """
    data = dict()
    with open(filename) as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row["name"]
            data[name] = {
                "name": name,
                "mother": row["mother"] or None,
                "father": row["father"] or None,
                "trait": (True if row["trait"] == "1" else
                          False if row["trait"] == "0" else None)
            }
    return data


def powerset(s):
    """
    Return a list of all possible subsets of set s.
    """
    s = list(s)
    return [
        set(s) for s in itertools.chain.from_iterable(
            itertools.combinations(s, r) for r in range(len(s) + 1)
        )
    ]


def joint_probability(people, one_gene, two_gene, have_trait):
    joint = 1.00
    for p in people:
        p_info = people[p]
        if p in two_gene:
            gene = 2
        elif p in one_gene:
            gene = 1
        else:
            gene = 0

        # probability of having gene
        if p_info['mother'] is None and p_info['father'] is None:
            p_gene = PROBS["gene"][gene]
        else:
            # function to calculate the probability of passing the gene to a child
            def pass_prob(parent_name):
                mut_prob = PROBS["mutation"]
                if parent_name in two_gene:
                    return 1 - mut_prob
                elif parent_name in one_gene:
                    return 0.5
                else:
                    return mut_prob

            pm = pass_prob(p_info['mother'])
            pf = pass_prob(p_info['father'])

            if gene == 2:  # two parents pass
                p_gene = pm * pf
            elif gene == 1:  # one parent only
                p_gene = pm * (1 - pf) + (1 - pm) * pf
            else:  # no parent passes
                p_gene = (1 - pm) * (1 - pf)

        # probability of trait given gene
        has_trait = p in have_trait
        p_trait = PROBS["trait"][gene][has_trait]

        joint *= p_gene * p_trait

    return joint


def update(probabilities, one_gene, two_gene, have_trait, p):
    """
    Add to `probabilities` a new joint probability `p`.
    Each p should have their "gene" and "trait" distributions updated.
    Which value for each distribution is updated depends on whether
    the p is in `have_gene` and `have_trait`, respectively.
    """
    for person in probabilities:
        gene = 0
        if person in one_gene:
            gene = 1
        elif person in two_gene:
            gene = 2
        probabilities[person]["gene"][gene] += p
        
        trait = False
        if person in have_trait:
            trait = True
        probabilities[person]["trait"][trait] += p
    
    return


def normalize(probabilities):
    """
    Update `probabilities` such that each probability distribution
    is normalized (i.e., sums to 1, with relative proportions the same).
    """
    for pdata in probabilities.values():
        for dist in pdata.values():
            total = sum(dist.values())
            if total == 0:
                continue
            for key in dist:
                dist[key] /= total


if __name__ == "__main__":
    main()
