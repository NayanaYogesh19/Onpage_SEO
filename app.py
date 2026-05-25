from fastapi import FastAPI

from pydantic import BaseModel

from agents.seo_optimizer import run_seo_agent

from tools.excel_exporter import export_excel


app = FastAPI()


# -----------------------------------
# REQUEST MODEL
# -----------------------------------

class SEORequest(BaseModel):

    website_url: str

    company_name: str

    max_pages: int = 5


# -----------------------------------
# HOME
# -----------------------------------

@app.get("/")

async def root():

    return {

        "message": "SEO Workbook Agent Running"
    }


# -----------------------------------
# ANALYZE
# -----------------------------------

@app.post("/analyze")

async def analyze(request: SEORequest):

    # RUN SEO AGENT

    results = await run_seo_agent(

        request.website_url,

        request.company_name,

        request.max_pages
    )

    # -----------------------------------
    # GENERATE EXCEL
    # -----------------------------------

    excel_file = export_excel(results)

    # -----------------------------------
    # RETURN RESPONSE
    # -----------------------------------

    return {

        "results": results,

        "excel_file": excel_file
    }