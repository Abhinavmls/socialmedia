from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.db import IntegrityError
from django.shortcuts import render, get_object_or_404
from .models import Post, Profile, likepost, Followers
from django.db.models import Q
from django.shortcuts import get_object_or_404

from django.shortcuts import redirect

def home(request):
    if not request.user.is_authenticated:
        return redirect('loginn')

    following_users = Followers.objects.filter(follower=request.user).values_list('user', flat=True)
    posts = Post.objects.filter(Q(user=request.user) | Q(user__in=following_users)).distinct().order_by('-created_at')
    profile_obj = get_object_or_404(Profile, user=request.user)

    return render(request, 'main.html', {'posts': posts, 'profile': profile_obj})

def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email    = request.POST.get('email')
        password = request.POST.get('password')
        try:
            user = User.objects.create_user(username=username, email=email, password=password)
            # Signal will create Profile automatically, but this is fine too:
            Profile.objects.get_or_create(user=user)
            auth_login(request, user)
            return redirect('/')
        except IntegrityError:
            return render(request, 'signup.html', {'message': 'User already exists!'})
    return render(request, 'signup.html')

def loginn(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            auth_login(request, user)
            return redirect('/')
        return render(request, 'login.html', {'message': 'Invalid credentials!'})
    return render(request, 'login.html')

def logout_view(request):
    auth_logout(request)
    return redirect('/')

def upload(request):
    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect('loginn')
        # Make sure the input name matches your form (see Step 7)
        image = request.FILES.get('image') or request.FILES.get('image_upload')
        caption = request.POST.get('caption', '')
        if image:
            Post.objects.create(user=request.user, image=image, caption=caption)
        return redirect('/')
    return redirect('/')

def likes(request, id):
    if request.method == 'GET' and request.user.is_authenticated:
        p = Post.objects.get(id=id)
        username = request.user.username
        existing = likepost.objects.filter(post_id=p.id, username=username).first()
        if existing is None:
            likepost.objects.create(post_id=p.id, username=username)
            p.no_of_likes += 1
        else:
            existing.delete()
            p.no_of_likes = max(0, p.no_of_likes - 1)
        p.save()
    return redirect('/#' + str(id))

def explore(request):
    posts = Post.objects.all().order_by('-created_at')
    user_profile = None
    if request.user.is_authenticated:
        user_profile, _ = Profile.objects.get_or_create(user=request.user)
    return render(request, 'explore.html', {'posts': posts, 'profile': user_profile})

def profile(request, username):
    # Get the user whose profile we are viewing
    user_obj = get_object_or_404(User, username=username)
    
    # Get or create profile for the viewed user
    user_profile = get_object_or_404(Profile, user=user_obj)
    
    # Get all posts by this user
    user_posts = Post.objects.filter(user=user_obj).order_by('-created_at')
    user_post_length = user_posts.count()
    
    follow_unfollow = 'follow'
    user_followers_count = Followers.objects.filter(user=user_obj).count()
    user_following_count = Followers.objects.filter(follower=user_obj).count()
    
    # Check if the logged-in user is following this profile
    if request.user.is_authenticated:
        if Followers.objects.filter(follower=request.user, user=user_obj).exists():
            follow_unfollow = 'unfollow'
    
    # Handle profile update if the logged-in user is viewing their own profile
    if request.user.is_authenticated and request.user == user_obj:
        if request.method == 'POST':
            bio = request.POST.get('bio', '')
            location = request.POST.get('location', '')
            user_profile.bio = bio
            user_profile.location = location
            
            if request.FILES.get('profilepic'):
                user_profile.profilepic = request.FILES.get('profilepic')
            
            user_profile.save()
            return redirect(f'/profile/{username}/')
    
    context = {
        'user_object': user_obj,
        'user_profile': user_profile,
        'user_posts': user_posts,
        'user_post_length': user_post_length,
        'follow_unfollow': follow_unfollow,
        'user_followers': user_followers_count,
        'user_following': user_following_count,
    }
    
    return render(request, 'profile.html', context)




def home_posts(request, id):
    # Fetch post by id
    post = get_object_or_404(Post, id=id)
    return render(request, 'post_detail.html', {'post': post})

def my_profile(request):
    if not request.user.is_authenticated:
        return redirect('loginn')
    return redirect('profile', username=request.user.username)

def follow(request):
    if request.method == 'POST' and request.user.is_authenticated:
        # Get the user object to follow/unfollow
        user_to_follow = get_object_or_404(User, username=request.POST.get('user'))
        current_user = request.user

        # Check if already following
        existing = Followers.objects.filter(follower=current_user, user=user_to_follow).first()
        if existing:
            existing.delete()  # Unfollow
        else:
            Followers.objects.create(follower=current_user, user=user_to_follow)  # Follow

        return redirect(f'/profile/{user_to_follow.username}/')
    else:
        return redirect('/')
    
def delete(request, id):
    post = Post.objects.get(id=id)
    post.delete()
    return redirect('/profile/'+request.user.username)

def search_results(request):
    query = request.GET.get('q')
    users = Profile.objects.filter(user__username__icontains=query)
    posts = Post.objects.filter(caption__icontains=query)
    return render(request, 'search_user.html', {'query': query, 'users': users, 'posts': posts})

