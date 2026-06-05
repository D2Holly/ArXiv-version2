"""
main
"""
import arxiv
from urllib.request import urlretrieve
import time
import itertools

def test_function(test):
    """
    Docstring for test_function
    
    :param test: Description
    """
    if test == 1:
        return True
    elif test == 0:
        return False
    else:
        return "Unknown error"


def query_amount():

    def user_request_amount(request_amount):
        try:
            if int(request_amount) <= 0:
                print("Please enter a number greater than 0")
                return False

            return True

        except ValueError:
            print("Please enter a valid number")
            return False


    valid_request_amount = False
    while valid_request_amount is False:
        #allow the user to pick how many results they would like
        amount = input("\n\nHow many results would you like? (EG: 1)\n>")
        valid_request_amount = user_request_amount(amount)

    print(amount)
    return amount



def run_app():
    amount = query_amount()
    #allow the user to pick what they would like to search
    user_query = input("\n\nWhat would you like to search?\n>")
    print(user_query)


    # Construct the default API client.
    client = arxiv.Client()

    # Search for the 10 most recent articles matching the keyword "computing."
    search = arxiv.Search(
    # Search using keyword computing (can be changed to anything)
    query = user_query,
    # Stops us from getting too many results
    max_results = int(amount),
    # Allows us to get the most up-to-date results
    sort_by = arxiv.SortCriterion.Relevance
    )

    #count how many results are found
    no_of_results = 0

    print("Thinking...")
    #get our results list using .results() from arxiv library
    # Convert the islice generator into a standard list immediately
    try:
        # 1. Grab the lazy generator stream
        generator = client.results(search)

        # 2. Slice the stream to exactly what the user wanted.
        # This forces the underlying library to drop its 100-chunk default.
        limited_generator = itertools.islice(generator, int(amount))

        # 3. Compile the strictly limited stream into a list
        results = list(limited_generator)

    except arxiv.HTTPError as e:
        print(f"❌ Failed to fetch search list from arXiv: {e}")
        return



    for result in results:
        no_of_results = no_of_results + 1
        print("\n")
        print("result number: "+ str(no_of_results))

        #output the title of the current result
        print(result.title)
        clean_title = result.title
        for char in ["/", "\\", ":", "?", "*", '"', "<", ">", "|"]:
            clean_title = clean_title.replace(char, "")

        #output the url of the current result
        print(result.entry_id)

        print ('Authors: %s' % ', '.join(author.name for author in result.authors) ) 
        #output the publish date of the current result 
        #changed to date only
        print(result.published.strftime("%Y-%m-%d"))

        try:
            #download the PDF of the current result with a custom filename (filepath)
            filepath = f"app/outputs/{clean_title}.pdf"
            # arxiv removed support for .download_pdf from api
            urlretrieve(result.pdf_url, filepath)
            print("Successfully downloaded: " + clean_title)

        except Exception as e:
            #stop the code if httperror occurs
            print(f"Error occurred while downloading PDF for: {clean_title} -> {e}")        
            #f.write(result.summary)
            #f.close()

            print("PDF not downloaded as it does not exist in ArXiv or the link is broken")
            print("Summary of article downloaded instead")

        print("\nGetting result...")
        time.sleep(4)
        
    # Moving the "no results" check down here using your counter
    if no_of_results == 0:
        print("No results found for your query")
    else:
        print(no_of_results, "results downloaded as PDFs successfully")



if __name__ == "__main__":
    run_app()