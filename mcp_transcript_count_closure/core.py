
def run(data):
    pages=data["pages"]
    if not isinstance(pages,list) or len(pages)>1000:
        raise ValueError("pages")
    source=set()
    totals=set()
    repeated=set()
    for page in pages:
        total,names=page.get("reported_total"),page["names"]
        if total is not None:
            if type(total) is not int or total<0:
                raise ValueError("total")
            totals.add(total)
        if not isinstance(names,list) or len(names)>10000:
            raise ValueError("names")
        for name in names:
            if not isinstance(name,str) or not name:
                raise ValueError("name")
            if name in source:
                repeated.add(name)
            source.add(name)
    return dict(observed_unique=len(source),reported_totals=sorted(totals),duplicate_names=sorted(repeated),
                matching_declared_total=(len(source) in totals) if len(totals)==1 else None)
