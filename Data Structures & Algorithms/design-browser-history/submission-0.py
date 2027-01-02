class BrowserHistory:

    def __init__(self, homepage: str):
        self.homepage = Page(homepage)
        self.currentpage = self.homepage

    def visit(self, url: str) -> None:
        # create newPage
        newpage = Page(url)
        self.currentpage.nextpage = newpage
        newpage.prevpage = self.currentpage
        self.currentpage = newpage
        

    def back(self, steps: int) -> str:
        count = 0
        curr = self.currentpage

        while count != steps and curr.prevpage:
            curr = curr.prevpage
            count += 1
        self.currentpage = curr
        return self.currentpage.pagename 

    def forward(self, steps: int) -> str:
        count = 0
        curr = self.currentpage

        while count != steps and curr.nextpage:
            curr = curr.nextpage
            count += 1
        self.currentpage = curr
        return self.currentpage.pagename 

class Page:

    def __init__(self, url):
        self.pagename = url
        self.prevpage = None
        self.nextpage = None 

# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)