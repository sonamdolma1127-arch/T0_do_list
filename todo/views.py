from django.shortcuts import render, redirect, get_object_or_404
from.models import Week
def week (request):
    week= Week.objects.all()
    return render(request,'week.html',{"week":week})

def create_week(request):
    if request.method == "POST":
        task=request.POST.get('task')
        date=request.POST.get('date')
        complete=request.POST.get('complete')
        priority=request.POST.get('priority')

        Week.objects.create(
            task=task,
            date=date,
            complete=complete,
            priority=priority,
        )

        return redirect('week')

    return render(request, 'create.html')

def edit_week(request, id):
    week=get_object_or_404(Week, id=id)
    if request.method=="POST":
        week.task=request.POST.get('task')
        week.date=request.POST.get('date')
        week.complete=request.POST.get('complete')
        week.priority=request.POST.get('priority')
        week.save()
        return redirect('week')
    return render(request,'edit.html',{'week':week})

def delete_week(request, id):
    week=get_object_or_404(Week,id=id)
    if request.method=="POST":
        week.delete()
        return  redirect("week")
    return render(request,"delete.html",{"week":week})




