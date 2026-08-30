"""Content for the 20 service pages (12 family + 8 cosmetic).

Copy carried over from the live site; only spelling/punctuation cleaned up.
Section tuples: ("h2", text) | ("p", text) | ("ul", [items]) | ("img", src, alt)
"""

# Sidebar order matches the live site's Family/Cosmetic menus.
FAMILY_NAV = [
    ("implants", "Implants"),
    ("extractions", "Extractions"),
    ("root-canal-therapy", "Root Canal Therapy"),
    ("nightguard", "Nightguard"),
    ("sleep-apnea-snore-gaurd", "Sleep Apnea/Snore Guard"),
    ("cleanings-prophylaxis-exam", "Exam/Cleaning"),
    ("home-care", "Home Care"),
    ("dental-x-rays", "Dental X-Rays"),
    ("dental-sealants", "Dental Sealants"),
    ("sports-mouth-guards", "Sports Mouth Guards"),
    ("childrens-dentistry", "Children’s Dentistry"),
    ("potential-dangers", "Potential Dangers"),
]

COSMETIC_NAV = [
    ("dentures", "Dentures"),
    ("snap-on-smile", "Snap-On-Smile"),
    ("crowns", "Crowns"),
    ("veneers", "Veneers"),
    ("bonding", "Bonding"),
    ("bridges", "Bridges"),
    ("invisalign", "Reveal Clear Aligners"),
    ("whitening", "Whitening"),
]

FAMILY_PAGES = {
    "implants": {
        "title": "Implants - Healthy Smile",
        "h1": "Dental Implants",
        "desc": "A dental implant replaces the natural root of a tooth, enabling a permanent replacement of teeth. Dental implants at Healthy Smile in Grand Rapids, Michigan.",
        "sections": [
            ("h2", "What is an implant?"),
            ("p", "A dental implant replaces the natural root of a tooth. It is used to fix a tooth or group of teeth. Implants are placed into the jawbone enabling a permanent replacement of teeth. This is often preferable to the inconvenience of a bridge or removable dentures."),
            ("h2", "Who does an implant benefit?"),
            ("p", "An implant benefits anyone who needs to replace a lost tooth or a group of teeth. It prevents teeth from shifting into the gap caused by missing teeth and improves the ability to chew. Implants are recommended for those desiring a more permanent solution than removable dentures. Another benefit is that it does not need to be anchored to surrounding teeth as does a bridge."),
            ("h2", "How is it done?"),
            ("p", "The placement of an implant is a two-fold process. First, the implant is placed into the jaw bone, creating an artificial root for a tooth to attach to, and a healing cap is placed over it to allow it to heal. The implant becomes securely fused with the jawbone after a few short months, and the new permanent tooth can then be attached securely in place."),
        ],
    },
    "extractions": {
        "title": "Extractions - Healthy Smile",
        "h1": "Extractions",
        "desc": "A dentist's first priority is to restore, save and repair your natural teeth, but sometimes a tooth needs to be removed. Tooth extractions at Healthy Smile in Grand Rapids.",
        "sections": [
            ("p", "A dentist’s first priority is to help restore, save and repair your natural teeth. However, sometimes a tooth needs to be removed due to decay, disease or trauma. Having a tooth removed or “pulled” is called a tooth extraction. Before the extraction, you will be given an anesthetic to reduce your discomfort. Your mouth will remain numb for a few hours after the extraction. While your mouth is numb, you’ll want to be careful not to bite your cheek, lip or tongue."),
            ("h2", "Post-Op Instructions"),
            ("p", "After the extraction, do not eat any foods that require chewing while your mouth is numb. The numbness should go away within a few hours. If it doesn’t, contact your dentist. If you’re prescribed medicine to control pain and inflammation, or to prevent infection, use it only as directed. After a tooth is removed, you may have some discomfort and notice some swelling. This is normal. To help reduce swelling and pain, try applying an ice bag or cold, moist cloth to your face. Your dentist may give you specific instructions on how long and how often to use a cold compress. If you have any questions or concerns feel free to always contact the office."),
        ],
    },
    "root-canal-therapy": {
        "title": "Root Canal Therapy - Healthy Smile",
        "h1": "Root Canal Therapy",
        "desc": "Root canal therapy removes infected tooth pulp and seals the root canals to prevent future infections. Gentle root canal treatment at Healthy Smile in Grand Rapids.",
        "sections": [
            ("h2", "What is Root Canal Therapy?"),
            ("p", "The removal of tooth pulp including the diseased nerves and blood vessels of a tooth followed by the filling of the root canals (now empty areas) with a special sealer to prevent future infections."),
            ("h2", "Who does root canal therapy benefit?"),
            ("p", "There are several reasons why someone would benefit from root canal therapy. First, if tooth decay has reached the living tissue inside of the tooth (tooth pulp). Second, if an infection has developed inside or at the tip of a root, and lastly if a tooth has experienced injury or trauma."),
            ("h2", "How is it done?"),
            ("p", "First the tooth is cleaned and a rubber dam is placed inside your mouth to protect the tooth from wetness caused by saliva. Next Dr. Ona will remove the tooth decay, pulp, nerve tissue, and infection-causing bacteria in the area. The tooth is cleaned once again and a special sealer is used to fill the affected area. In order to further strengthen the tooth, a crown is recommended that will protect the tooth from breaking and restore it to full use."),
        ],
    },
    "nightguard": {
        "title": "Nightguard - Healthy Smile",
        "h1": "Night Guards",
        "desc": "Custom night guards protect your teeth from grinding (bruxism) and relieve pressure on your jaw. Custom-fitted night guards at Healthy Smile in Grand Rapids.",
        "sections": [
            ("p", "Night guards are helpful for bruxism (teeth grinding) caused by sleep disorder, crooked or missing teeth, or stress. Night guards are custom made by your dentist from soft material to fit your teeth. These tend to be of a higher quality and superior fit, as they are made in a special laboratory from an impression of your mouth carefully taken by a dental professional. This is generally a more expensive device than one purchased over-the-counter, but can be more comfortable to wear. The night guard slips over the upper and lower teeth and prevents contact between them. It helps relieve some pressure of grinding or clenching, which can damage delicate jaw joints. Regardless of where a night guard is purchased, its main function is to prevent the surfaces of your teeth from grinding together, causing you to chip and crack your teeth and strain your jaw muscles."),
        ],
    },
    "sleep-apnea-snore-gaurd": {
        "title": "Sleep Apnea/Snore Guard - Healthy Smile",
        "h1": "Sleep Apnea / Snore Guard",
        "desc": "Custom-fitted SHIMS II devices help prevent snoring and sleep apnea by opening the airway during sleep. Snore guards at Healthy Smile in Grand Rapids.",
        "sections": [
            ("h2", "Do you wake up feeling like you did not get a good night’s sleep?"),
            ("p", "The term apnea means “no breath”. In a percentage of people the relaxation of the muscles during sleep can allow the structures of the nose and mouth to fall backwards against the back wall of the throat. This can cause constriction of the airway. Snoring is the noise made when there is a partial obstruction of the airway. Obstructive sleep apnea is the complete stoppage of breathing for short intervals due to this type of constriction."),
            ("p", "Healthy Smile recommends SHIMS II, which are custom-fitted acrylic devices to help prevent snoring and sleep apnea. SHIMS II allow the lower jaw to be positioned forward to open up the airway so that air can pass easily through the throat. Another benefit of SHIMS II is the ability to easily distribute oral medications that benefit the teeth and mouth. You can also use them to whiten your teeth by simply placing a whitening product in the SHIMS II while wearing them."),
            ("p", "Simple and comfortable, SHIMS II are an easy way to sleep quietly and more comfortably! If you are interested in this product, please contact our office for more information."),
        ],
    },
    "cleanings-prophylaxis-exam": {
        "title": "Exam/Cleaning - Healthy Smile",
        "h1": "Exam / Cleaning",
        "desc": "Professional cleanings are an integral part of the long-term health of your teeth and gums. Exams and cleanings at Healthy Smile in Grand Rapids, Michigan.",
        "sections": [
            ("h2", "It is very important to keep your teeth and gums in good health. We can help you maintain a healthy smile for a lifetime."),
            ("p", "Professional cleanings or prophylaxis are an integral part of the long-term health of your teeth and gums. When you attend your professional cleaning your dental hygienist is able to completely remove any tartar or plaque that has built up between your visits. Also, she will polish your teeth giving them a renewed luster."),
        ],
    },
    "home-care": {
        "title": "Home Care - Healthy Smile",
        "h1": "Home Care",
        "desc": "Brushing, flossing and rinsing: how to care for your teeth at home between visits. Home care guidance from Healthy Smile in Grand Rapids, Michigan.",
        "sections": [
            ("h2", "Brushing"),
            ("p", "Properly brushing your teeth 2-3 times daily will help prevent tooth decay by removing the plaque that forms on your teeth."),
            ("h2", "Flossing"),
            ("p", "Flossing removes food particles and plaque build-up between teeth and below your gums that brushing alone cannot eliminate. Floss is now available in various forms. For example, many people find hand-held flossers more convenient."),
            ("h2", "Rinsing"),
            ("p", "Rinsing your mouth with an ADA-approved over-the-counter antimicrobial rinsing agent is very important, especially following meals after which you could not brush. This simple act can help prevent cavities and strengthen teeth. Another important daily rinsing agent is fluoride. Swishing for 30 seconds after brushing allows the fluoride to saturate the teeth, which helps keep the teeth strong and healthy."),
        ],
    },
    "dental-x-rays": {
        "title": "Dental X-Rays - Healthy Smile",
        "h1": "Dental X-Rays",
        "desc": "Modern digital dental X-rays are very safe, using 80% less radiation than traditional X-rays. State-of-the-art imaging at Healthy Smile in Grand Rapids.",
        "sections": [
            ("h2", "Are dental X-rays safe?"),
            ("p", "Modern dental X-rays are very safe. At Healthy Smile we use only state-of-the-art, digital, low-radiation machines. Digital X-rays allow Dr. Ona to view the X-ray immediately without any processing time. It also uses 80% less radiation than traditional X-ray. The amount of radiation you are exposed to over the course of a weekend in some major cities is considered more than the amount in a dental office."),
            ("h2", "How do they help me?"),
            ("p", "Dental X-rays allow Dr. Ona to not only check for hidden tooth decay between your teeth, but also cysts, cancerous and non-cancerous tumors, bone levels around teeth, and the health and location of teeth that have not surfaced yet."),
            ("img", "assets/img/xray.jpg", "Dental X-ray equipment at Healthy Smile"),
        ],
    },
    "dental-sealants": {
        "title": "Dental Sealants - Healthy Smile",
        "h1": "Dental Sealants",
        "desc": "Sealants are a plastic coating that bonds to the surface of teeth to seal grooves and prevent decay. Dental sealants at Healthy Smile in Grand Rapids, Michigan.",
        "sections": [
            ("h2", "What is it?"),
            ("p", "Sealants are like a plastic coating which bonds to the surface of selected teeth to seal the grooves and prevent decay."),
            ("h2", "Who do they benefit?"),
            ("p", "Sealants are most beneficial to children, especially if they are placed soon after new teeth have become fully visible. Adults with deep fissures in their teeth can also benefit from sealants."),
            ("h2", "How are they placed?"),
            ("p", "In a very easy procedure the tooth surface is cleaned and the sealant is simply brushed on and immediately set with a special U.V. light."),
        ],
    },
    "sports-mouth-guards": {
        "title": "Sports Mouth Guards - Healthy Smile",
        "h1": "Sports Mouth Guards",
        "desc": "Custom-made sports mouth guards offer the best possible fit and protection for athletes of all ages. Custom mouth guards at Healthy Smile in Grand Rapids.",
        "sections": [
            ("h2", "Why custom-made mouth guards?"),
            ("p", "These mouthguards are specially made for each person’s individual mouth by taking an impression of your teeth. After the impression is completed it is used to fabricate the mouthguard so that it fits your teeth just right. Custom-made mouth guards may be slightly more expensive than commercially produced mouthpieces, but they offer the best possible fit and protection and are the most comfortable. They also come in a number of team colors."),
            ("h2", "Why are they important?"),
            ("p", "Facial and head injuries can be sustained in nearly every game, from “contact” sports such as football, soccer and basketball, to “non-contact” sports like baseball, gymnastics, bicycling or skateboarding. Damage to the teeth, lips, tongue and jaws are frequent occurrences in both children and adults."),
        ],
    },
    "childrens-dentistry": {
        "title": "Children's Dentistry - Healthy Smile",
        "h1": "Children’s Dentistry",
        "desc": "Comprehensive, compassionate dental care for children and adolescents, building a Dental Home for your child. Children's dentistry at Healthy Smile in Grand Rapids.",
        "sections": [
            ("h2", "Children & Adolescents"),
            ("p", "At Ona Healthy Smile we provide comprehensive dental care for children and adolescents. All members of our team are committed to creating a compassionate and stress-free dental experience for your child."),
            ("p", "Our office, as well as the American Academy of Pediatrics (AAP), the American Dental Association (ADA), and the American Academy of Pediatric Dentistry (AAPD), all recommend establishing a “Dental Home” for your child by one year of age. Children who have a dental home are more likely to receive appropriate preventive and routine oral health care. The Dental Home is intended to provide a place for your child to experience positive dental treatment that can grow along with your child."),
            ("h2", "Braces"),
            ("p", "Braces are usually applied before or during the teen years for very good reasons. Before the teen years, the transition from baby teeth to permanent teeth can be utilized in space management, as can the growth aspect of the bone around the teeth. During the teen years the permanent teeth can be moved to the proper position due to the bone being more pliable."),
            ("h2", "The goal"),
            ("p", "Our goal is to make your child’s first visit to the dentist enjoyable and positive. We are also committed to creating an environment where our patients and their parents can play an active role in preventing oral dental disease and providing quality treatment to correct existing problems. Our team welcomes questions from our kid patients along with parent questions. We want you to feel part of our team in preventing oral dental disease, so we will provide you with information and education, so you can make informed decisions about your child’s dental health. One of the passions of our team is to provide our young patients with the foundation for a lifetime of excellent dental health."),
        ],
    },
    "potential-dangers": {
        "title": "Potential Dangers - Healthy Smile",
        "h1": "Potential Dangers",
        "cta_topic": "your oral health",
        "desc": "Things to look out for: oral piercings and mouth jewelry, sugary snacks, and tobacco all carry real risks to your oral health. Learn more from Healthy Smile.",
        "sections": [
            ("h2", "Mouth Jewelry — are there dangers in an oral piercing procedure?"),
            ("p", "While many people (male and female) like oral piercings and believe that it will make them a different, cooler, or more fashionable person, too few fully understand the dangers involved with the actual piercing procedure and their ongoing oral health. Knowing these risks upfront will help you make an informed decision on whether an oral piercing is a good choice for you."),
            ("h2", "The major dangers associated with having an oral piercing include the following:"),
            ("ul", [
                "Piercing site infection. Infections are possible anywhere on the body if your protective skin has been opened or injured. Your mouth houses a massive quantity of bacteria which greatly increases the risk of such an infection. These infections can be very severe in people with known or unknown health problems that may not be addressed before the piercing is done.",
                "Heavy and/or prolonged bleeding due to damaging the tongue’s blood vessels with the piercing needle.",
                "Swelling and nerve damage in and around the pierced area. Swelling is very common after a piercing and, in contrast to the ear, the tongue is rarely if ever at rest, further increasing both the amount and timeframe of the swelling.",
                "The National Institutes of Health has warned that oral piercing may be a factor in the transmission of hepatitis B, C, D, and G.",
                "Lastly, the wound created by an oral piercing creates the risk for endocarditis. This disease is known by the serious inflammation of the heart tissues and is caused by oral bacteria entering the bloodstream.",
            ]),
            ("h2", "What are the ongoing risks of having oral jewelry?"),
            ("ul", [
                "Tooth damage, including chipping or cracking existing teeth as well as damaging past restorations (fillings, crowns, bridges, etc.).",
                "Change or interference in normal oral function can be caused by oral jewelry because it stimulates more saliva, and may get in the way of the simple process of chewing or talking.",
                "When you visit your dentist your mouth jewelry can interfere with X-rays taken of your teeth and may limit your dentist’s ability to properly diagnose problems and recommend treatments.",
                "Finally, as all our mothers have said, “don’t put that in your mouth or you will choke on it.” It may seem like it will never happen to you, but you do run the risk of choking on your oral jewelry if it becomes free in your mouth.",
            ]),
            ("h2", "Snacks"),
            ("p", "Every day adults, children and everyone in between are faced with crucial decisions about what to eat or drink and when to do so. Eating habits that are linked to good oral health include eating fruits and vegetables and drinking plenty of water. These foods contain less of the sugar which oral bacteria live on. Imagine, if you are always snacking on sugary foods, you are essentially creating a bacteria factory. These bacteria, in turn, are releasing acids as they consume the sugars that remain in your mouth after a snack. The acids produced by the bacteria destroy little bits of your enamel and eventually a cavity forms, causing you pain and costing you money to fix."),
            ("p", "By snacking right, drinking plenty of water, brushing twice a day, or even simply eating sugary foods only with a large meal you can reduce your risk of tooth decay and in return live a more satisfying, comfortable life."),
            ("h2", "Tobacco"),
            ("p", "Tobacco products including cigarettes, cigars, and smokeless or chewing tobacco are not only addictive but are also major factors in many oral health problems. The use of any of these products greatly increases the risk of developing oral cancer and gum disease. In addition to these major risks, they commonly cause oral discomfort in the form of hot/cold sensitivity, tooth discoloration, and bad breath."),
        ],
    },
}

COSMETIC_PAGES = {
    "dentures": {
        "title": "Dentures - Healthy Smile",
        "h1": "Dentures",
        "desc": "Dentures are a removable full or partial set of artificial teeth, custom fitted over several visits. Dentures at Healthy Smile in Grand Rapids, Michigan.",
        "sections": [
            ("h2", "What are dentures?"),
            ("p", "Dentures are a removable full or partial set of artificial teeth."),
            ("h2", "Who benefits from having dentures?"),
            ("p", "A wide variety of people benefit from dentures. If all of the upper or lower teeth are missing or need to be replaced, a complete or full denture is made. If several of the upper or lower teeth are lost, a partial denture can be made."),
            ("h2", "How are dentures made?"),
            ("p", "It generally requires several appointments over several weeks to complete the denture process. On the first visit, impressions are made of your teeth and measurements are taken to ensure proper fit and style for your dentures. Over the course of your next visits, you will have trial sessions where Dr. Ona will re-check and adjust the shape, fit and, if necessary, the coloration of the dentures. On your final visit, the dentures will be precisely placed and checked again to ensure a proper fit and finish."),
            ("h2", "Longevity and maintenance"),
            ("p", "Dr. Ona will provide you with specific instructions about how to care for your dentures. Dentures will last many years, but eventually they may have to be readjusted, repaired, or even remade. This is due to normal wear and normal changes in the ridge height of your mouth."),
        ],
    },
    "snap-on-smile": {
        "title": "Snap-On-Smile - Healthy Smile",
        "h1": "Snap-On-Smile",
        "cta_topic": "Snap-On-Smile",
        "desc": "Snap-On-Smile is a thin, removable resin appliance that snaps over your teeth for an instantly improved smile. Available at Healthy Smile in Grand Rapids.",
        "sections": [
            ("h2", "What is Snap-On-Smile?"),
            ("p", "Snap-On-Smile is a thin, specialized resin material that is fabricated to snap over your actual teeth and can be removed like any dental appliance. Snap-On-Smile can be made as thin as .5mm without compromising strength. Its simple patented design allows you to eat without impinging upon the gums."),
            ("h2", "Who will benefit from Snap-On-Smile?"),
            ("p", "If stains, chips, missing teeth or other imperfections have you hiding your smile, Snap-On-Smile is perfect for you. Snap-On-Smile can provide the beautiful smile you have always longed for."),
            ("h2", "How is it done?"),
            ("p", "After your consultation, upper and lower impressions of your teeth will be taken. Then you and Dr. Ona will choose from 23 color shades and 18 smile designs. Lastly, your case is sent to Snap-On-Smile Creations for fabrication. Within 4 weeks, your beautiful smile is ready to wear."),
        ],
    },
    "crowns": {
        "title": "Crowns - Healthy Smile",
        "h1": "Crowns",
        "desc": "A dental crown replaces the top of a tooth that has been fractured, treated, or worn away by decay. Crowns at Healthy Smile in Grand Rapids, Michigan.",
        "sections": [
            ("img", "assets/img/crowns.jpg", "Illustration of a dental crown being placed on a prepared tooth"),
            ("h2", "What are crowns?"),
            ("p", "The crown of your tooth is the visible part of your tooth, the part above the gum line. A dental crown (commonly called a crown or cap) is a replacement of the top of the tooth if it has been fractured, endodontically treated, or worn away by decay."),
            ("h2", "Who does a crown benefit?"),
            ("p", "Anyone with extensive damage or a generally weak tooth will benefit from the protection given by the covering nature of a crown."),
            ("h2", "How is it done?"),
            ("p", "Dr. Ona will remove any decay and prepare the tooth for a crown to be fit over your tooth. An impression of the prepared tooth will be made, and a temporary crown will be placed over the prepared tooth to protect it from the environment. Once the permanent crown is finished a few weeks later, the temporary will be removed. The permanent crown will then be carefully checked to ensure proper fit and then cemented over the prepared tooth."),
        ],
    },
    "veneers": {
        "title": "Veneers - Healthy Smile",
        "h1": "Veneers",
        "desc": "Veneers are thin, tooth-colored porcelain shells custom designed to cover the front of your teeth and enhance your smile. Veneers at Healthy Smile in Grand Rapids.",
        "sections": [
            ("h2", "What are veneers?"),
            ("p", "Veneers are thin tooth-colored porcelain shells that are custom designed to cover the front of your teeth. Veneers enhance your current smile."),
            ("h2", "Who does a veneer benefit?"),
            ("p", "Veneers can be used by anyone who wishes to improve the appearance of their stained, chipped or rough-edged teeth; they can fill gaps between front teeth; or they can be used to change the shape, length or contour of teeth in view while smiling."),
            ("h2", "How is it done?"),
            ("p", "Porcelain veneers are individually created to match or enhance your current smile. After a small amount of your enamel is removed, the veneers are fixed directly to the front of your teeth. The portion of your teeth that lost enamel will be protected from decay by the veneer."),
        ],
    },
    "bonding": {
        "title": "Bonding - Healthy Smile",
        "h1": "Bonding",
        "desc": "Bonding uses a color-matched resin to restore chipped teeth, close gaps, and even out stained or discolored teeth. Dental bonding at Healthy Smile in Grand Rapids.",
        "sections": [
            ("h2", "What is bonding?"),
            ("p", "Bonding uses a resin that is color-matched to your teeth which permits the restoration of chipped teeth, the removal of unsightly gaps between front teeth, or the even coloration of stained and discolored teeth."),
            ("h2", "Who does bonding benefit?"),
            ("p", "Bonding can benefit anyone with the following problem areas: gaps between front teeth, slightly chipped and rough-edged teeth, or even someone with stained and discolored teeth."),
            ("h2", "How is it done?"),
            ("p", "First, a dental resin is shaded to exactly match your tooth coloration. Once the correct color is achieved the resin is sculpted to the desired shape and hardened with a harmless ultraviolet light."),
        ],
    },
    "bridges": {
        "title": "Bridges - Healthy Smile",
        "h1": "Bridges",
        "desc": "A dental bridge is a fixed artificial replacement for missing teeth, held in place by the supporting teeth on either side. Bridges at Healthy Smile in Grand Rapids.",
        "sections": [
            ("h2", "What is a bridge?"),
            ("p", "A bridge is a fixed (non-removable) artificial replacement for missing teeth. It is held in place by the supporting teeth on either side of the gap."),
            ("h2", "Who does a bridge benefit?"),
            ("p", "A bridge can often be used to replace a lost tooth or a group of teeth. It will prevent the remaining teeth from shifting into the space, and it will improve chewing ability. Bridges are recommended for those who would like a more permanent solution than a removable partial."),
            ("h2", "How is it done?"),
            ("p", "The bridge is modeled specifically to match your surrounding teeth. It can be attached by preparing the adjacent teeth for crowns with the bridge tooth in the middle."),
        ],
    },
    "invisalign": {
        "title": "Reveal Clear Aligners - Healthy Smile",
        "h1": "Reveal Clear Aligners",
        "desc": "Reveal clear aligners straighten teeth without braces using a series of invisible, removable and comfortable aligners. Available at Healthy Smile in Grand Rapids.",
        "sections": [
            ("h2", "What is Reveal?"),
            ("p", "Reveal is a great alternative to traditional metal braces! Reveal uses a series of invisible, removable and comfortable aligners that no one can tell you are wearing. Reveal is made with 3-D computer imaging technology and has been proven effective."),
            ("h2", "Why would I want Reveal?"),
            ("p", "Not only are the aligners invisible, they are removable, so you can eat, drink, floss and brush as usual while in treatment. The Reveal aligners are very comfortable, with no metal to cause mouth abrasions during treatment. No metal and wires typically means you spend less time in your dentist’s office getting adjustments. Reveal also allows you to view your own virtual treatment plan when you start so you can see how beautiful your teeth will look upon treatment completion."),
            ("h2", "How does Reveal work?"),
            ("p", "You wear each set of custom-made aligners for about 2 weeks, removing them only to eat, drink, brush and floss. As you replace each aligner with the next in the series, your teeth will move little by little, week by week, until they have straightened to the final position Dr. Ona has prescribed. Total treatment time averages approximately 12 months but does vary from case to case."),
        ],
    },
    "whitening": {
        "title": "Whitening - Healthy Smile",
        "h1": "Teeth Whitening",
        "desc": "Whitening is a simple, non-invasive procedure that lifts stains regular brushing can't erase. In-office teeth whitening at Healthy Smile in Grand Rapids, Michigan.",
        "sections": [
            ("p", "If you are unhappy with the “color” of your smile, tooth whitening may be a perfect solution. As we age our teeth discolor for a variety of reasons, causing a dingy smile. But most stains are easily removed. The active ingredient in tooth whiteners is peroxide. When applied, the peroxide breaks down, allowing oxygen to enter your teeth to remove the unwanted color without harming the structure of your teeth. The result — a beautiful smile. It is important to take the condition of your teeth into account before starting a whitening program. If you have veneers, bonding or implants, they will not respond to the whitening solution and will need to be adjusted once the bleaching is complete."),
            ("h2", "What is whitening?"),
            ("p", "Whitening is a simple, non-invasive procedure that gets below the surface to lift stains that regular brushing can’t erase. It is used to make teeth whiter, with dental bleaching agents and/or other tooth cleaning measures."),
            ("h2", "Who does whitening benefit?"),
            ("p", "Many people want whiter teeth because they feel that it will make them look more attractive. Whitening benefits anyone with unwanted stains caused by anything from tobacco to age."),
            ("h2", "In-office 2-hour whitening"),
            ("p", "This is a one-time procedure that offers a quick solution for teeth whitening. The procedure entails a concentrated peroxide gel placed on your teeth and allowed to remain in place, requiring about 2 hours of chair time."),
        ],
    },
}
