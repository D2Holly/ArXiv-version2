"""
main
"""
import arxiv
from urllib.request import urlretrieve
import time
import itertools

def test_function(test):
    """
    Test function to see if CI pipeline on GitHub Actions is functional
    """
    if test == 1:
        return True
    elif test == 0:
        return False
    else:
        return "Unknown error"


def query_amount():
    """
    Function that retreieves the user's input for how many results they would like,
    and insures it is an valid integer to prevent a Value Error later on in the code.
    """
    #helper function to check if user's input is the correct data type
    def user_request_amount(request_amount):
        try:
            #ensure that the request amount is greater than 0
            if int(request_amount) <= 0:
                print("Please enter a number greater than 0")
                return False

            return True
        
        #if the input is not a number/integer
        except ValueError:
            print("Please enter a valid number")
            return False

    #loop checker
    valid_request_amount = False

    #loop until user enters a correct value
    while valid_request_amount is False:
        #allow the user to pick how many results they would like
        amount = input("\n\nHow many results would you like? (EG: 1)\n>")
        #user helper function to verify input
        valid_request_amount = user_request_amount(amount)

    print(amount)
    return amount



def query_topic():
    """
    Function that retrieves the topic that the user would like to search, and ensures that it
    is not empty
    """
    #allow the user to pick what they would like to search
    def valid_topic_check(query):
        """
        Helper function that checks to see if the user's query is not empty or None
        
        :param query: A string containing the user's query
        """
        if query == "" or query is None:
            print("Please enter a word or phrase")
            return False

        return True

    #loop checker
    valid_request_topic = False

    #loop until user enters a correct value
    while valid_request_topic is False:
        #allow the user to pick a topic they would like to search ArXiv for
        user_query = input("\n\nWhat would you like to search?\n>")
        valid_request_topic = valid_topic_check(user_query)

    print(user_query)
    return user_query


def get_search_param(user_query, amount):
    """
    Creates a search request for ArXiv
    
    :param user_query: A string containing the user's query
    :param amount: An integer containing the max amount of results
    """
    #search for the [amount] most relevant articles matching the keyword/phrase [query]
    search = arxiv.Search(
        #search using the user's query
        query = user_query,
        #stops us from getting too many results, capping at the user's desired amount
        max_results = int(amount),
        #allows us to get the most up-to-date results (can be changed to most recent)
        sort_by = arxiv.SortCriterion.Relevance
    )

    return search



def get_results(client, search, amount):
    """
    A function that converts the result from client.results() and slices it to allow
    the results to be printed via a for loop later. It also ensures that we do not hit
    a rate limiter
    
    :param client: Description
    :param search: Search parameters for ArXiv's client
    :param amount: An integer containing the max amount of results
    """
    print("Thinking...")
    #get our results list using .results() from arxiv library
    try:
        #get our results and pop it into a variable
        generator = client.results(search)

        #slice the stream to exactly what the user wanted
        #this forces the underlying library to drop its 100 result default
        limited_generator = itertools.islice(generator, int(amount))

        #compile our results into a list to look through
        results = list(limited_generator)

    #if we hit a rate limiter, or the server is down
    except arxiv.HTTPError as e:
        print(f"❌ Failed to fetch search list from arXiv: {e}")
        return False

    return results


def clean_result_title(title):
    """
    A function that replaces any characters in the article's title to ensure the pdf associated with it can be
    downloaded with an appropriate file name and without issues
    
    :param title: A string containing the current result's title from the for loop
    """
    clean_title = title
    #list of characters that may interfere with the file name during download
    for char in ["/", "\\", ":", "?", "*", '"', "<", ">", "|"]:
        #replace any found item with a blank space
        clean_title = clean_title.replace(char, "")

    return clean_title


def display_authors(result):
    """
    A function that displays all authors credited on an article
    
    :param result: A class containing the current result from the results for loop
    """
    print('Authors: %s' % ', '.join(author.name for author in result.authors))


def download_papers(clean_title, result):
    """
    Docstring for download_papers
    
    :param clean_title: A string containing the article's title without conflicting characters
    :param result: A class containing the current result from the results for loop 
    """
    try:
        #download the PDF of the current result with a custom filename 
        filepath = f"app/outputs/{clean_title}.pdf"

        # arxiv removed support for .download_pdf() from api.
        # urlretrieve needed to be used instead
        urlretrieve(result.pdf_url, filepath)

        print("Successfully downloaded: " + clean_title)
        return True

    #if pdf does not exist
    except Exception as e: # pylint: disable=W0718

        #stop the code if httperror occurs
        print(f"Error occurred while downloading PDF for: {clean_title} -> {e}")        
        #f.write(result.summary)
        #f.close()

        print("PDF not downloaded as it does not exist in ArXiv or the link is broken")
        print("Summary of article downloaded instead")
        return False



def main():
    """
    Main code flow
    """
    print("\n")
    #how many results does the user want?
    amount = query_amount()
    #what does the user want to search?
    user_query = query_topic()
    #connect to ArXiv's client
    client = arxiv.Client()

    #create search parameters based on the user's preferences
    search = get_search_param(user_query, amount)
    #ask ArXiv to search their database for matches based on our search request
    results = get_results(client, search, amount)

    #counter
    no_of_results = 0
    for result in results:
        no_of_results = no_of_results + 1
        print("\n")
        #inform the user which result we are looking at currently
        print("result number: "+ str(no_of_results))

        #output the title of the current result
        print(result.title)
        #cleanse the title of the result to remove any characters that could affect a pdf download
        clean_title = clean_result_title(result.title)

        #output the url of the current result
        print(result.entry_id)

        #output all the credited authors
        display_authors(result)

        #output the publish date of the current result (date only)
        print(result.published.strftime("%Y-%m-%d"))

        #attempt to download paper
        download_papers(clean_title, result)
        print("\nGetting result...")

        #pause to account for ArXiv's new stricter API calling guidelines
        time.sleep(4)

    #if no results found from user's query
    if no_of_results == 0:
        print("No results found for your query")
    else:
        print(no_of_results, "results downloaded as PDFs successfully")



if __name__ == "__main__":
    main()
