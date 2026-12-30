import asyncio,json,sys
from pathlib import Path
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
async def main():
    server=Path.cwd()/'scripts'/'archive_history_mcp.py'
    async with stdio_client(StdioServerParameters(command=sys.executable,args=[str(server)])) as (r,w):
        async with ClientSession(r,w) as s:
            await s.initialize()
            cases=[('archive_recent_status',{}),('archive_recent_record',{'kind':'issue','number':362}),('archive_recent_record',{'kind':'pull_request','number':381}),('archive_recent_record',{'kind':'timeline','number':362}),('archive_recent_record',{'kind':'project_items','number':362}),('archive_recent_record',{'kind':'issue_field_values','number':362}),('archive_recent_record',{'kind':'local_commits'}),('archive_recent_record',{'kind':'ci_runs','limit':100})]
            for name,args in cases:
                result=await s.call_tool(name,args)
                if result.isError:
                    print(name,args,'ERROR',result.content[0].text[:250]); raise SystemExit(1)
                p=result.structuredContent or json.loads(result.content[0].text)
                assert p['ok']
                if name=='archive_recent_status':
                    print(json.dumps({'name':name,'counts':p['counts'],'timeline_events':p['timeline_events'],'assets':len(p['assets'])}))
                else:
                    if args['kind'] in ('project_items','issue_field_values'): assert json.loads(p['text'])
                    print(json.dumps({'name':name,'kind':args['kind'],'chars':p['total_chars'],'sha256':p['source_bytes_sha256'],'source':p['source']}))
asyncio.run(main())
