"""
main
"""
import arxiv
from urllib.request import urlretrieve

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


def queryFinaliser(queryInput):
    #count the loops
    i = 0
    #the final query to be used for .results()
    finalQuery = ""
    #finds the last item in list
    last_item = queryInput[-1]


    for item in queryInput:
        #get item from list
        currentItem = queryInput[i]
        #for testing if the code works
        print(currentItem)

        #add ti/au: + item from list to the final Query
        #selection will be either ti: or au: depending on what the user picks at the start
        finalQuery = finalQuery + queryInput[i]
        
        #check if the current item is the last one in the list
        #if it is the last time, don't add AND
        if item != last_item:
            #add AND onto the end
            finalQuery = finalQuery + " AND "
            #increase current loop count
            i=i+1


        #print for testing
        print(finalQuery)
        
    return finalQuery


def run_app():

    while True:
        #allow the user to pick how many results they would like
        noOfRequests = input("\n\nHow many results would you like? (EG: 1)\n>")
        try:
            if int(noOfRequests) <= 0:
                print("Please enter a number greater than 1")

        except TypeError:
            print("Please enter a number greater than 1")

        else:
            break



    #allow the user to pick what they would like to search
    userQuery = input("\n\nWhat would you like to search?\n>")
    print(userQuery)



    #split the users query for any spaces they include
    splitUserQuery = str.split(userQuery)
    print(splitUserQuery)




    #Go to function that turns the user's query into a query that can be searched properly
    finishedQuery = queryFinaliser(splitUserQuery)




    # Construct the default API client.
    client = arxiv.Client()


    # Search for the 10 most recent articles matching the keyword "computing."
    search = arxiv.Search(
    # Search using keyword computing (can be changed to anything)
    query = finishedQuery,
    # Stops us from getting too many results
    max_results = int(noOfRequests),
    # Allows us to get the most up-to-date results
    sort_by = arxiv.SortCriterion.Relevance
    )

    #count how many results are found
    noOfResults = 0


    #get our results list using .results() from arxiv library
    # Convert the islice generator into a standard list immediately
    results = list(client.results(search))

    print("\n\nThinking...")


    for result in results:
        noOfResults = noOfResults + 1
        print("\n")
        print("result number: "+ str(noOfResults))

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


    # Moving the "no results" check down here using your counter
    if noOfResults == 0:
        print("No results found for your query")
    else:
        print(noOfResults, "results downloaded as PDFs successfully")



if __name__ == "__main__":
    run_app()