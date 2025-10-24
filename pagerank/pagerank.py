import os
import random
import re
import sys

DAMPING = 0.85
SAMPLES = 10000


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python pagerank.py corpus")
    corpus = crawl(sys.argv[1])
    ranks = sample_pagerank(corpus, DAMPING, SAMPLES)
    print(f"PageRank Results from Sampling (n = {SAMPLES})")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")
    ranks = iterate_pagerank(corpus, DAMPING)
    print(f"PageRank Results from Iteration")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")


def crawl(directory):
    """
    Parse a directory of HTML pages and check for links to other pages.
    Return a dictionary where each key is a page, and values are
    a list of all other pages in the corpus that are linked to by the page.
    """
    pages = dict()

    # Extract all links from HTML files
    for filename in os.listdir(directory):
        if not filename.endswith(".html"):
            continue
        with open(os.path.join(directory, filename)) as f:
            contents = f.read()
            links = re.findall(r"<a\s+(?:[^>]*?)href=\"([^\"]*)\"", contents)
            pages[filename] = set(links) - {filename}

    # Only include links to other pages in the corpus
    for filename in pages:
        pages[filename] = set(
            link for link in pages[filename]
            if link in pages
        )

    return pages


def transition_model(corpus, page, damping_factor):
    """
    Return a probability distribution over which page to visit next,
    given a current page.

    With probability `damping_factor`, choose a link at random
    linked to by `page`. With probability `1 - damping_factor`, choose
    a link at random chosen from all pages in the corpus.
    """
    # get all linked to pages titles in a dictionary
    # divide the dampened probability across all linked to pages and set as initial probability.
    # make another dict, call probability dict. Assign each link (including current a value of dampened probabilty)
    # divide undampened probability (1 - d) over full links count
    # add to the probability of each page from the start numoflinks * probability of each link
    probability_dict = {}
    
    p_per_page = (1 - damping_factor) / len(corpus)  # 1 to include current page
    for p in list(corpus.keys()):
        probability_dict[p] = p_per_page
    
    links = corpus[page]
    if links:
        p_per_link = (damping_factor) / len(links)
        for p in links:
            probability_dict[p] = probability_dict[p] + p_per_link
        
    return probability_dict


def sample_pagerank(corpus, damping_factor, n):
    """
    Return PageRank values for each page by sampling `n` pages
    according to transition model, starting with a page at random.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    # Make dictionary call corpus_count.
    # Choose a random page at first as initial sample. 
    # Add one to that pages count
    
    # Loop Start loop for n - 1
    # get transition model of curr page.
    # run random selection on transition model.
    # update sample count of resulting page from random selection
    # Loop end
    
    # For each page in the pages count dict. update the value of the page as value/n
    sample_count = {x: 0 for x in corpus}
    keys = list(corpus.keys())
    page = random.choice(keys)
    sample_count[page] = sample_count[page] + 1
    
    for i in range(n - 1):
        model = transition_model(corpus, page, damping_factor)
        keys = list(model.keys())
        weights = list(model.values())
        page = random.choices(
            population=keys,
            weights=weights,
            k=1
        )[0]  # Used to return a random page from a list with given weights.
        sample_count[page] = sample_count[page] + 1
        
    probabilities = {x: (count / n) for x, count in sample_count.items()}
        
    return probabilities


def iterate_pagerank(corpus, damping_factor):
    """
    Return PageRank values for each page by iteratively updating
    PageRank values until convergence.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    # Create a curr pagerank dict with values assigned as (1 - d) / N 
    # create a new pageRank dict with empty values.
    
    # DO while: the current page rank - the old page rank > 0.001
    # for every page in corpus
    # Find all pages that link to current page. via iterating corpus
    # For each page calcualte x as Get the value of totalnumber of links / currpageRank of page
    # add (1 - d)/N plus X. Save this as new Page rank.
    # update difference as new diff if higher.
    # end for loop
    
    N = len(corpus)
    init_score = 1 / N
    term1 = (1 - damping_factor) / N
    curr_pageRanks = {x: init_score for x in corpus.keys()}
    
    while True:
        next_pageRanks = {}
        max_diff = 0
        for curr_page in corpus:
            term2 = 0
            for other_page, other_links in corpus.items():  
                other_links = corpus.keys() if not other_links else other_links
                if curr_page not in other_links:
                    continue
                term2 += damping_factor * curr_pageRanks[other_page] / len(other_links)
            next_pageRanks[curr_page] = term1 + term2
            max_diff = max(max_diff, abs(next_pageRanks[curr_page] - curr_pageRanks[curr_page]))
        
        curr_pageRanks = next_pageRanks.copy()
        if max_diff < 0.001:
            break
    
    return curr_pageRanks
        

if __name__ == "__main__":
    main()
