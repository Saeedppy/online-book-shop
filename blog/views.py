
from django.shortcuts import render,get_object_or_404,redirect
from django.urls import reverse,reverse_lazy
from .models import *
from django.contrib.auth.decorators import login_required
from django.views import View
from django.views.generic.base import TemplateView
from django.views.generic import ListView,DetailView
from django.views.generic.edit import CreateView,UpdateView,DeleteView
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from account_module.models import User
from product_module.models import *
from order_module.models import *
from .forms import *
from django.http import HttpResponseRedirect 
from utils.somewhere import handle_uploaded_file
from weblog.models import *
from django.db.models import Q 
from django.db.models import Case, When, IntegerField, Value




class HomePageListView(ListView):
    template_name = 'blog/home.html'
    model = Category
    context_object_name = 'categories'
    paginate_by = 6 

    def get_queryset(self,**kwargs):
        return Category.objects.filter(is_active=True)

    def get_context_data(self,**kwargs):
        context = super().get_context_data(**kwargs)
        headers=Header.objects.filter(is_active=True)[:3]
        last_articles = Article.objects.filter(status=True)[:4]
        context['headers']=headers
        context['last_articles']=last_articles
        return context


class AboutUsView(View):
    def get(self,request):
        context={}
        return render(request,'blog/about-us.html',context)
    


class StoreView(View):
    def get(self,request):
        context={}
        return render(request,'blog/store.html',context)
  


class BlogView(View):
    def get(self,request):
        context={
        }
        return render(request,'blog/blog.html',context)

    def post(self,request):

        context={
    
        }
        return render(request,'blog/blog.html',context)
    


class SuccessView(TemplateView):
    template_name = "blog/success.html"


class SearchNavbarView(View):
    def get(self,request):
        search_navbar = request.GET.get('search_navbar', '').strip()
        search_result = Product.objects.none()
        if search_navbar:
            search_result = Product.objects.annotate(
                score=Case(
                    When(title__icontains=search_navbar, then=Value(3)),
                    When(author__icontains=search_navbar, then=Value(2)),
                    When(category__name__icontains=search_navbar, then=Value(1)),
                    default=Value(0),
                    output_field=IntegerField() 
                )
            ).filter(score__gt=0).order_by('-score')
        context={
            'search_result': search_result,
            'search_navbar': search_navbar,
        }
        return render(request,'blog/search_result.html',context)


    def post(self,request):
        pass






class SingleProductView(View):
    def get(self,request):
        context={}
        return render(request,'blog/single-product.html',context)














#
# class ProductListView(ListView):
#     template_name= 'blog/book_list.html'
#     model = Product
#     context_object_name = 'products'
#
#     def get_queryset(self,**kwargs):
#         category_slug = kwargs['category_slug']
#         category = get_object_or_404(Category,slug=category_slug)
#         return Product.objects.filter(category=category)
#
#     def get_context_data(self,**kwargs):
#         context = super().get_context_data(**kwargs)
#         if self.request.user.is_authenticated:
#             customer = self.request.user
#             cart, created = Cart.objects.get_or_create(customer=customer)
#             cart_items = CartItem.objects.filter(cart=cart)
#             context['cart_items'] = cart_items
#             return context
#
#         else:
#              pass
#

            # user = User.objects.create_user(username=str('{self.request.id}'),email='')
            # customer = Customer.objects.get_or_create(user=user)
            # cart, created = Cart.objects.get_or_create(customer=customer)
            # cart_items = CartItem.objects.get_or_create(cart=cart)
            # context['cart_items'] = cart_items
            # # redirect to login or show error
            # return context




# # @method_decorator(login_required,name='dispatch')
# class AddToCartView(View):
#     def post(self,request,*args,**kwargs):
#         category_slug = request.POST.get('category_slug')
#         quantity = int(request.POST.get('quantity',1))
#         customer,created = Customer.objects.get_or_create(user=self.request.user)
#         book_id = request.POST.get('book_id')
#         book = get_object_or_404(Book,id=book_id)
#         cart, created = Cart.objects.get_or_create(customer=customer,is_paid=False)
#         cart_item, created =  CartItem.objects.get_or_create(
#             cart=cart,
#             book=book,
#             defaults={'quantity':quantity}
#         )
#         if not created:
#             cart_item.quantity += quantity
#             cart_item.save()
#             return HttpResponse('<script>location.reload();</script>')
#
#         if request.headers.get('HX-Request') == 'true':
#             return render(request, 'blog/cart_snippet.html', {'cart':cart, 'cart_item':cart_item})
#
#         return redirect('blog:book_list', category_slug=category_slug)
#



# # ن درسته
# class BookDetailView(DetailView):
#     template_name = 'blog/book_detail.html'
#     model = Product
#     context_object_name = 'book'

# درسته
# class ArticoleCreateView(CreateView):
#     template_name = 'blog/articole.html'
#     model = Articole
#     fields = ['title','content']
#     success_url = reverse_lazy('blog:articole_create')
#
#درسته
# class ArticoleUpdateView(UpdateView):
#     template_name = 'blog/articole.html'
#     model = Articole
#     fields = ['title','content']
#     success_url = reverse_lazy('blog:home')
#
#درسته
# class ArticoleDeleteView(DeleteView):
#     template_name = 'blog/articole_delete.html'
#     model = Articole
#     fields =['title','content']
#     success_url = reverse_lazy('blog:home')



#@method_decorator(login_required,name='dispatch')
#class AddToCartView(View):
#    def post(self,request,*args,**kwargs):
 #       category_slug = request.POST.get('category_slug')
 #       quantity = int(request.POST.get('quantity',1))
 #       book_id = request.POST.get('book_id')
 #       book = get_object_or_404(Book,id=book_id)
#        customer = request.user.customer

 #       cart, created = Cart.objects.get_or_create(
 #           customer=customer,
 #           is_paid=False
  #      )

 #       cart_item, created = CartItem.objects.get_or_create(
 #           cart=cart,
 #           book=book,
 #           defaults={'quantity':quantity}

  #      )

  #      if not created:
 #           cart_item.quantity += quantity
  #          cart_item.save()
#
        #این کد پس از اضافه کردن گزینه سبد را آماده(خالی)میکنه
  #      return HttpResponse('<script>location.reload();</script>')

        #این میگه که چک کن اگه درخواست از نوع اچ تی ام ایکس بود >
        #فقط این قسمت رفرش بشه و کل صفحه رفرش نشه
  #      if request.headers.get('HX-Request') == 'true':
   #         return render(request,'blog/cart_snippet.html',{'cart':cart})

 #       return redirect('blog:book_list',category_slug=category_slug)




# این درسته
# class RemoveFromCartView(View):
#     def post(self,request,*args,**kwargs):
#         item_id = request.POST.get('item_id')
#         cart_item = get_object_or_404(CartItem,id=item_id)
#         cart_item.delete()
#         if request.headers.get('HX-Request') == 'true':
#             return render(request, 'blog/cart_snippet.html', {'cart':cart})
#         return HttpResponse('<script>location.reload();</script>')
#         return redirect('blog:book_list',category_slug=category_slug)





# class RemoveFromCartView(View):
#     def post(self,request,*args,**kwargs):
#
#         category_slug = request.POST.get('category_slug')
#         customer = request.user.customer
#         item_id = request.POST.get('item_id')
#         cart = Cart.objects.filter(customer=customer)
#         if not cart:
#             return redirect('blog:book_list', category_slug=category_slug)
#         cart_item = CartItem.objects.filter(
#             cart=cart,
#             id=item_id,
#         )
#         if cart_item:
#             cart_item.delete()
#
#         return HttpResponse('<script>location.reload();</script>')

        #
        # if request.headers.get('HX-Request') == 'true':
        #     return render(request, 'blog/cart_snippet.html', {'cart':cart})
        #
        #
        # return redirect('blog:book_list', category_slug=category_slug)



#class BookdetailView(TemplateView):
 #   template_name = 'blog/book_detail.html'

 #   def get_context_data(self,**kwargs):
 #       context = super().get_context_data(**kwargs)
 #       detail_slug = kwargs['detail_slug']
 #       book = Book.objects.filter(slug=detail_slug)
 #       context['book'] = book
 #       return context








#class HomeListView(ListView):
  #  template_name = 'blog/home2.html'
  #  model = Category
  #  context_object_name = 'products'

   # def get_queryset(self):
   #     base_query = super(HomeListView,self).get_queryset()
   #     data =  base_query.filter(is_active=True)
   #     return data






#def home(request):
#    articles = Article.objects.all()

    #headers_2 = get_object_or_404(Header_2,is_active=True)
 #   books = Book.objects.all()
 #   categories = Category.objects.all()


    #articles = Article.objects.filter(status='d')
  #  context={
 #       'articles':articles,
        #'headers_1': headers_1,
        #'headers_2': headers_2,
 #       'books': books,
 #       'categories':categories,
#    }
 #   return render(request, "blog/home2.html", context)




#class BookListByCategoryView(ListView):
#    template_name = 'blog/book_list.html'
#    model = Book
 #   context_object_name = 'books'
 #   paginate_by = 10
#
 #   def get_context_data(self,**kwargs):
 #       context= super().get_context_data()
 #       category_slug = self.kwargs['category_slug']
 #       category = Category.objects.get(slug=category_slug)
 #       context['books'] = Book.objects.filter(category=category)
 #       context['category'] = Category.objects.get(slug=category_slug
#
   #                                                )
   #     return context



#@login_required
#def books_by_category(request,category_id):
 #   category = get_object_or_404(Category,id=category_id)
 #   books = Book.objects.filter(category=category)

  #  cart_items = CartItem.objects.filter(user=request.user)
    #if not cart_items.exists():
    #    return redirect('blog:login_page')

   # order = Order.objects.create(user=request.user)
  #  total_price = 0

    #for item in cart_items:
    #    order_item = CartItem.objects.create(
     #       order=order,
     #       user = request.user,
    #        book=item.book,
     #       quantity= item.quantity,
     #   )
      #  total_price += item.book.price * item.quantity

    #order.total_price = total_price
    #order.save()

    #cart_items.delete()



   # context={
     #   'books':books,
    #    'category':category,
     #   'cart_items':cart_items,
     #   'order':order,
#
   # }
    #return render(request,'blog/book_list.html',context)











