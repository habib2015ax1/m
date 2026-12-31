import re, random
from colorama import Fore,init


init(autoreset=True)


destination ={
    "beaches":["Saadiyat Beach Abu Dhabi, UAE", "Jumeirah Beach Dubai, UAE", "Kite Beach Dubai, UAE", "Al Marjan Island Beach Ras Al Khaimah, UAE", "Flamingo Beach Ras Al Khaimah, UAE", "Qurum Beach Muscat, Oman", "Al Mughsail Beach Salalah, Oman", "Anse Source d,Argent La Digue, Seychelles", "Anse Lazio Praslin, Seychelles", "Nungwi Beach Zanzibar, Tanzania", "Diani Beach Kwale County, Kenya", "Camps Bay Beach Cape Town, South Africa", "Boulders Beach Simon's Town, South Africa", "Tofo Beach Inhambane, Mozambique", "Legzira Beach Sidi Ifni, Morocco", "Navagio Beach Zakynthos, Greece", "Elafonissi Beach Crete, Greece", "Balos Lagoon Crete, Greece", "Myrtos Beach Kefalonia, Greece", "Playa de Ses Illetes Formentera, Spain", "Playa de La Concha San Sebastián, Spain", "Playa de Bolonia Tarifa, Spain", "Cala Macarella Menorca, Spain", "Praia da Marinha Algarve, Portugal", "Praia do Camilo Lagos, Portugal", "Praia da Falésia Albufeira, Portugal", "Spiaggia dei Conigli Lampedusa, Italy", "Cala Goloritzé Sardinia, Italy", "Tropea Beach Calabria, Italy", "Positano Spiaggia Grande Amalfi Coast, Italy", "Palombaggia Beach Corsica, France", "Plage de Pampelonne Saint-Tropez, France", "Étretat Beach Normandy, France", "Zlatni Rat Brač, Croatia", "Stiniva Cove Vis, Croatia", "Ölüdeniz Fethiye, Turkey", "Kaputaş Beach Kaş, Turkey", "Reynisfjara Black Sand Beach Vík, Iceland", "Durdle Door Beach Dorset, United Kingdom", "Kynance Cove Cornwall, United Kingdom", "White Beach Boracay, Philippines", "Nacpan Beach El Nido, Philippines", "Alona Beach Bohol, Philippines", "Railay Beach Krabi, Thailand", "Maya Bay Koh Phi Phi Leh, Thailand", "Freedom Beach Phuket, Thailand", "Sunrise Beach Koh Lipe, Thailand", "Nusa Dua Beach Bali, Indonesia", "Kelingking Beach Nusa Penida, Indonesia", "Pink Beach Komodo Island, Indonesia", "Tanjung Aan Beach Lombok, Indonesia", "Pantai Cenang Langkawi, Malaysia", "Long Beach Perhentian Kecil, Malaysia", "An Bang Beach Hoi An, Vietnam", "Bai Sao Phu Quoc, Vietnam", "Radhanagar Beach Havelock Island, India", "Palolem Beach Goa, India", "Varkala Beach Kerala, India", "Unawatuna Beach Galle, Sri Lanka", "Mirissa Beach Matara, Sri Lanka", "Fulhadhoo Beach Baa Atoll, Maldives", "Veligandu Island Beach North Ari Atoll, Maldives", "Yonaha Maehama Beach Miyako Island, Japan", "Shirahama Beach Wakayama, Japan", "Haeundae Beach Busan, South Korea", "Grace Bay Providenciales, Turks and Caicos", "Seven Mile Beach Grand Cayman, Cayman Islands", "Eagle Beach Oranjestad, Aruba", "Flamenco Beach Culebra, Puerto Rico", "Trunk Bay St. John, U.S. Virgin Islands", "Pink Sands Beach Harbour Island, Bahamas", "Varadero Beach Matanzas, Cuba", "Bavaro Beach Punta Cana, Dominican Republic", "Negril Seven Mile Beach Negril, Jamaica", "Crane Beach St. Philip, Barbados", "Tulum Beach Quintana Roo, Mexico", "Playa Norte Isla Mujeres, Mexico", "Playa Balandra La Paz, Mexico", "Playa Manuel Antonio Puntarenas, Costa Rica", "Santa Teresa Beach Nicoya Peninsula, Costa Rica", "Lanikai Beach Oahu, Hawaii, USA", "Kaanapali Beach Maui, Hawaii, USA", "Clearwater Beach Florida, USA", "Coronado Beach San Diego, California, USA", "Cannon Beach Oregon, USA", "Baía do Sancho Fernando de Noronha, Brazil", "Copacabana Beach Rio de Janeiro, Brazil", "Ipanema Beach Rio de Janeiro, Brazil", "Lopes Mendes Ilha Grande, Brazil", "Tayrona Cabo San Juan Santa Marta, Colombia", "Anakena Beach Easter Island, Chile", "Tortuga Bay Galápagos, Ecuador", "Mancora Beach Piura, Peru", "Whitehaven Beach Whitsunday Island, Australia", "Bondi Beach Sydney, Australia", "Hyams Beach Jervis Bay, Australia", "Cable Beach Broome, Australia", "Wineglass Bay Tasmania, Australia", "Cathedral Cove Coromandel Peninsula, New Zealand", "Matira Beach Bora Bora, French Polynesia"],
    "mountains":["Mount Everest in Nepal and China", "K2 in Pakistan and China", "Kangchenjunga in Nepal and India", "Lhotse in China and Nepal", "Makalu in Nepal and China", "Cho Oyu in China and Nepal", "Dhaulagiri I in Nepal", "Manaslu in Nepal", "Nanga Parbat in Pakistan", "Annapurna I in Nepal", "Gasherbrum I in Pakistan and China", "Broad Peak in Pakistan and China", "Gasherbrum II in Pakistan and China", "Shishapangma in China", "Gyachung Kang in Nepal and China", "Annapurna II in Nepal", "Gasherbrum IV in Pakistan", "Himalchuli in Nepal", "Distaghil Sar in Pakistan", "Ngadi Chuli in Nepal", "Khunyang Chhish in Pakistan", "Masherbrum in Pakistan", "Nanda Devi in India", "Chomo Lonzo in China", "Batura Sar in Pakistan", "Rakaposhi in Pakistan", "Namcha Barwa in China", "Kanjut Sar in Pakistan", "Kamet in India", "Dhaulagiri II in Nepal", "Saltoro Kangri in Pakistan and India", "Kumbhakarna in Nepal", "Tirich Mir in Pakistan", "Gurla Mandhata in China", "Saser Kangri I in India", "Chogolisa in Pakistan", "Kongur Tagh in China", "Shispare in Pakistan", "Trivor in Pakistan", "Gangkhar Puensum in Bhutan and China", "Gongga Shan in China", "Annapurna III in Nepal", "Skyang Kangri in Pakistan and China", "Changtse in China", "Kula Kangri in China and Bhutan", "Kongur Tiube in China", "Mamostong Kangri in India", "Saser Kangri II E in India", "Muztagh Ata in China", "Ismoil Somoni Peak in Tajikistan", "Saser Kangri III in India", "Noshaq in Afghanistan and Pakistan", "Pumari Chhish in Pakistan", "Passu Sar in Pakistan", "Yukshin Gardan Sar in Pakistan", "Teram Kangri I in China and India", "Jongsong Peak in India, China, and Nepal", "Malubiting in Pakistan", "Gangapurna in Nepal", "Jengish Chokusu in Kyrgyzstan and China", "K12 in Pakistan and India", "Yangra in Nepal and China", "Sia Kangri in Pakistan, China, and India", "Momhil Sar in Pakistan", "Kabru North in India and Nepal", "Skil Brum in Pakistan and China", "Haramosh Peak in Pakistan", "Istor-o-Nal in Pakistan", "Ghent Kangri in Pakistan and India", "Ultar in Pakistan", "Rimo I in India", "Churen Himal in Nepal", "Teram Kangri III in India and China", "Sherpi Kangri in Pakistan and India", "Labuche Kang in China", "Kirat Chuli in Nepal and India", "Saraghrar in Pakistan", "Jomolhari in Bhutan and China", "Chamlang in Nepal", "Chongtar in China", "Baltoro Kangri in Pakistan", "Siguang Ri in China", "The Crown in China", "Gyala Peri in China", "Porong Ri in China", "Baintha Brakk in Pakistan", "Yutmaru Sar in Pakistan", "K6 in Pakistan", "Kangpenqing in China", "Muztagh Tower in Pakistan and China", "Mana Peak in India", "Diran in Pakistan", "Labuche Kang III in China", "Putha Hiunchuli in Nepal", "Apsarasas Kangri in India and China", "Mukut Parbat in India and China", "Rimo III in India", "Langtang Lirung in Nepal", "Karjiang in China","Annapurna Dakshin in Nepal"],
     "cities":["Tokyo in Japan", "Delhi in India", "Shanghai in China", "Dhaka in Bangladesh", "São Paulo in Brazil", "Cairo in Egypt", "Mexico City in Mexico", "Beijing in China", "Mumbai in India", "Osaka in Japan", "Chongqing in China", "Karachi in Pakistan", "Kinshasa in the Democratic Republic of the Congo", "Lagos in Nigeria", "Istanbul in Turkey", "Buenos Aires in Argentina", "Kolkata in India", "Manila in the Philippines", "Guangzhou in China", "Tianjin in China", "Lahore in Pakistan", "Bangalore in India", "Rio de Janeiro in Brazil", "Shenzhen in China", "Moscow in Russia", "Chennai in India", "Bogotá in Colombia", "Jakarta in Indonesia", "Lima in Peru", "Paris in France", "Bangkok in Thailand", "Hyderabad in India", "Seoul in South Korea", "Nanjing in China", "Chengdu in China", "London in the United Kingdom", "Luanda in Angola", "Tehran in Iran", "Ho Chi Minh City in Vietnam", "Nagoya in Japan", "Xi'an in China", "Ahmedabad in India", "Wuhan in China", "Kuala Lumpur in Malaysia", "Hangzhou in China", "Suzhou in China", "Surat in India", "Dar es Salaam in Tanzania", "New York City in the United States", "Baghdad in Iraq", "Shenyang in China", "Riyadh in Saudi Arabia", "Hong Kong in China", "Foshan in China", "Dongguan in China", "Pune in India", "Santiago in Chile", "Haerbin in China", "Madrid in Spain", "Khartoum in Sudan", "Toronto in Canada", "Johannesburg in South Africa", "Belo Horizonte in Brazil", "Dalian in China", "Singapore in Singapore", "Qingdao in China", "Ji'nan in China", "Abidjan in Côte d'Ivoire", "Barcelona in Spain", "Yangon in Myanmar", "Addis Ababa in Ethiopia", "Alexandria in Egypt", "Saint Petersburg in Russia", "Nairobi in Kenya", "Chittagong in Bangladesh", "Guadalajara in Mexico", "Fukuoka in Japan", "Ankara in Turkey", "Hanoi in Vietnam", "Melbourne in Australia", "Monterrey in Mexico", "Sydney in Australia", "Zhengzhou in China", "Kabul in Afghanistan", "Jeddah in Saudi Arabia", "Phoenix in the United States", "Brasília in Brazil", "Casablanca in Morocco", "Xiamen in China", "Durban in South Africa", "Cape Town in South Africa", "Los Angeles in the United States", "Berlin in Germany", "Busan in South Korea", "Rome in Italy", "Dubai in the United Arab Emirates", "Montreal in Canada", "Chicago in the United States", "Taipei in Taiwan", "Madrid in Spain"]


} 

jokes =[
     "I told my wife she was drawing her eyebrows too high and she looked surprised", "Parallel lines have so much in common it is a shame they will never meet", "I threw a boomerang a few years ago and now I live in constant fear", "My wife told me to stop impersonating a flamingo so I had to put my foot down", "I used to play piano by ear but now I use my hands", "Why do scientists not trust atoms because they make up everything", "I am reading a book on anti-gravity and it is impossible to put down", "What do you call a fake noodle an impasta", "Why did the scarecrow win an award because he was outstanding in his field", "I would avoid the sushi if I was you it is a little fishy", "Want to hear a joke about construction I am still working on it", "Why do bicycles fall over because they are two-tired", "What do you call cheese that is not yours nacho cheese", "Why could the leopard not play hide and seek because he was always spotted", "What do you call a bear with no teeth a gummy bear", "Why did the math book look so sad because it had too many problems", "What do you call a sleeping dinosaur a dino-snore", "How do you organize a space party you planet", "Why did the golfer bring two pairs of pants in case he got a hole in one", "What do you call a fish wearing a bowtie sofishticated", "Why did the tomato turn red because it saw the salad dressing", "What do you call a snowman with a six-pack an abdominal snowman", "Why do seagulls fly over the ocean because if they flew over the bay they would be bagels", "What do you call a factory that makes okay products a satisfactory", "Why did the coffee file a police report it got mugged", "How does a penguin build its house igloos it together", "What do you call a belt made of watches a waist of time", "Why did the bicycle stand up by itself it was two-tired", "What do you call a can opener that does not work a can't opener", "Why do cows have hooves instead of feet because they lactose", "What do you call a pig that does karate a pork chop", "Why did the cookie go to the hospital because he felt crummy", "What do you call an alligator in a vest an investigator", "How do you make a tissue dance you put a little boogie in it", "Why did the stadium get hot after the game all the fans left", "What do you call a pony with a cough a little horse", "Why did the student eat his homework because the teacher told him it was a piece of cake", "What do you call a boomerang that does not come back a stick", "Why do bees have sticky hair because they use honeycombs", "What do you call a bear caught in the rain a drizzly bear", "How do you catch a squirrel climb a tree and act like a nut", "Why did the banana go to the doctor because it was not peeling well", "What do you call a dog magician a labracadabrador", "Why did the computer go to the doctor because it had a virus", "What do you call a duck that gets all As a wise quacker", "Why do elephants never use computers because they are afraid of the mouse", "What do you call a frog with no hind legs unhoppy", "Why did the music teacher go to jail because she got caught with too many sharp objects", "What do you call a sheep with no legs a cloud", "Why did the barber win the race because he knew all the shortcuts", "What do you call a sleeping bull a bulldozer", "Why did the picture go to jail because it was framed", "What do you call a snowman in summer a puddle", "Why did the tree go to the dentist to get a root canal", "What do you call a cow with no legs ground beef", "Why did the chicken join a band because it had the drumsticks", "What do you call a deer with no eyes no eye deer", "Why did the lamp fail school because it was not very bright", "What do you call a ghost with a broken leg a hoblin goblin", "Why did the man put his money in the freezer he wanted cold hard cash", "What do you call a bee that cannot make up its mind a maybe", "Why did the crab never share because he was shellfish", "What do you call a dinosaur that crashes his car Tyrannosaurus Wrecks", "Why did the melon jump into the lake it wanted to be a watermelon", "What do you call a horse that lives next door a neighbor", "Why did the egg hide because it was a little chicken", "What do you call a monkey that loves Doritos a chipmunk", "Why did the calendar get promoted because it had a lot of dates", "What do you call a snake that works for the government a civil serpent", "Why did the belt get arrested because it held up a pair of pants", "What do you call a witch at the beach a sand-witch", "Why did the broom get a promotion because it swept the competition", "What do you call a sad cup of coffee depresso", "Why did the clock get sick because it was run down", "What do you call a pile of cats a meowntain", "Why did the nose get tired because it was always running", "What do you call a potato with glasses a spec-tater", "Why did the shoe go to school to get a little smarter", "What do you call a train carrying bubblegum a chew-chew train", "Why did the wall get promoted because it held everything together", "What do you call a zebra out of focus a blurry horse", "Why did the pencil get a detention because it was pointless", "What do you call a cloud that is your friend a cumulonimbus pal", "Why did the grape stop in the middle of the road because it ran out of juice", "What do you call a fish with no eyes a fsh", "Why did the teddy bear say no to dessert because she was stuffed", "What do you call a vampire with a cold coffin", "Why did the sun go to school to get brighter", "What do you call a wizard who is bad at magic a muggle-up", "Why did the stadium smell bad because of all the foul balls", "What do you call a cat that loves to bowl an alley cat", "Why did the orange lose the race because it ran out of juice", "What do you call a bird that is afraid to fly a chicken", "Why did the moon skip dinner because it was full", "What do you call a cow that plays an instrument a moo-sician", "Why did the frog read the newspaper he wanted to know what was hoppening", "What do you call a sleeping pizza a pizz-zz-zza", "Why did the spoon go to bed early because it was stirred up", "What do you call a tiny mother a minimum","Why did the ruler get elected because it made good points",
]

def normalize_input(text):
    return re.sub(r"\s+"," ",text.strip().lower())



def recommend():
    print(Fore.CYAN + "travelbot:beaches,mountains, or cities")
    preference = input(Fore.YELLOW + "you")
    preference = normalize_input(preference)

    if preference in destination:
        suggestion = random.choice(destination[preference])
        print(Fore.GREEN + f"travelbot: How about {suggestion}!")
        print(Fore.CYAN + f"travelbot: do you like it?(yes/no)")
        answer = input(Fore.YELLOW +"you: ").lower()

        if answer == "yes":
         print(Fore.GREEN + f"travelbot; Awsome! enjoy {suggestion}!")
        elif answer == "no":
         print(Fore.RED + "travelbot:let's try another.")
         recommend()
        else:
         print(Fore.RED + "travelbot:I'll suggest again.")
         recommend()
    else:
        print(Fore.RED + "travelbot:sorry i don't have that type of destination.")
        recommend()


def packing_tips():
    print (Fore.CYAN + "traverlbot:where to go to?")
    location = normalize_input(input(Fore.YELLOW + "You: "))
    print(Fore.CYAN + "travelbot: How many days?")
    days = input(Fore.YELLOW + "You: ")

    print(Fore.GREEN + f"travelbot:packing tips for {days} days in {location}:")
    print(Fore.GREEN + "_pack verstile clothes.")
    print(Fore.GREEN + "_bring charger/adapter for charger.")
    print(Fore.GREEN + "_check wheater forcast.")
    print(Fore.GREEN + "_get a book/e reeder to read a book.")

def tell_joke():
    print(Fore.yellow + f"Travelbot:{random.choice(jokes)}")


def show_help():
    print(Fore.MAGENTA + "\nI can:")
    print(Fore.GREEN + "_suggest travel spots (say recommend)")
    print(Fore.GREEN + "_Offer packing tips (say packing)")
    print(Fore.GREEN + "_tell a joke (say 'joke')")
    print(Fore.CYAN + "_tyoe 'exit' or 'bye' to end.\n")

def chat():
    print(Fore.CYAN + "Hello i am travelbot")
    name = input(Fore.YELLOW + "what is yor name?")
    print(Fore.GREEN + f"Nice to meet you,{name}!")

    show_help()

    while True:
        user_input = input(Fore.YELLOW + f"{name}: ")
        user_input = input(normalize_input(user_input))

        if "recommend" in user_input or "suggest" in user_input:
             recommend()
        elif "pack" in user_input or "packing" in user_input:
             packing_tips()
        elif "joke" in user_input or "funny" in user_input:
             tell_joke()
        elif "help" in user_input:
             show_help()
        elif "exit" in user_input or "bye" in user_input:
            print(Fore.CYAN + "travelbot: safe travel! Goodbye!")
            break
        else:
          print(Fore.RED + "travelbot: Could you rephrase?")

if __name__ == "__main__":
    chat()

                            
            
  
   
   
   
   

       
