import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")
django.setup()

from django.apps import apps
from django.db import models

RAW = """
pets/African_Grey_Parrot.jpg -> media/pets/African_Grey_Parrot_wmkh2n
pets/American_Shorthair.jpg -> media/pets/American_Shorthair_y4dsph
pets/Australian_Shepherd.jpg -> media/pets/Australian_Shepherd_hpv4te
pets/Beagle.jpg -> media/pets/Beagle_ygsdj9
pets/bella.jpg -> media/pets/bella_dokqe0
pets/Bengal.jpg -> media/pets/Bengal_ndpmvm
pets/Blue_Parakeet.jpg -> media/pets/Blue_Parakeet_el2xes
pets/Border_Collie.jpg -> media/pets/Border_Collie_gstpgv
pets/Boxer.jpg -> media/pets/Boxer_osyj53
pets/Budgerigar.jpg -> media/pets/Budgerigar_mivpbn
pets/Budgerigar_o4qevJR.jpg -> media/pets/Budgerigar_o4qevJR_nyrvqc
pets/buno.jpg -> media/pets/buno_fiawas
pets/Californian_Rabbit.jpg -> media/pets/Californian_Rabbit_thgnnm
pets/Canary.jpg -> media/pets/Canary_fm0bid
pets/Cockatiel.jpg -> media/pets/Cockatiel_t4pthq
pets/Cockatoo.jpg -> media/pets/Cockatoo_unaimq
pets/Cocker_Spaniel.jpg -> media/pets/Cocker_Spaniel_irmii3
pets/Doberman.jpg -> media/pets/Doberman_vi09ks
pets/Dutch_Rabbit.jpg -> media/pets/Dutch_Rabbit_sqmdba
pets/English_Angora.jpg -> media/pets/English_Angora_vji7rg
pets/Finch.jpg -> media/pets/Finch_vmbju9
pets/Flemish_Giant.jpg -> media/pets/Flemish_Giant_mdfd3z
pets/French_Bulldog.jpg -> media/pets/French_Bulldog_ij5ieq
pets/Guinea_Pig.jpg -> media/pets/Guinea_Pig_uv6wif
pets/Guinea_Pig1.jpg -> media/pets/Guinea_Pig1_vcfx44
pets/Hamster.jpg -> media/pets/Hamster_nri4tn
pets/Holland_Lop.webp -> media/pets/Holland_Lop_e59iwh
pets/Husky.jpg -> media/pets/Husky_ethkro
pets/images.jpg -> media/pets/images_xvvpur
pets/Labrador.jpg -> media/pets/Labrador_tnvuji
pets/Lionhead.jpg -> media/pets/Lionhead_t1ysao
pets/Lovebird.jpg -> media/pets/Lovebird_i610v7
pets/luna.jpg -> media/pets/luna_zjijem
pets/Macaw.jpg -> media/pets/Macaw_yyr52u
pets/Maine_Coon.jpg -> media/pets/Maine_Coon_rvcrkb
pets/Maine_Coon2.jpg -> media/pets/Maine_Coon2_cglxa0
pets/max.jpg -> media/pets/max_zk0ojh
pets/milo.jpg -> media/pets/milo_u2bkxc
pets/Mini_Lop.jpg -> media/pets/Mini_Lop_u4pkif
pets/Mini_Rex.jpg -> media/pets/Mini_Rex_zraq9w
pets/Netherland_Dwarf.jpg -> media/pets/Netherland_Dwarf_xvvdet
pets/Pomeranian.jpg -> media/pets/Pomeranian_u57uss
pets/Poodle.jpg -> media/pets/Poodle_jt2xq9
pets/Ragdoll.jpg -> media/pets/Ragdoll_eaknyn
pets/Rocky.jpg -> media/pets/Rocky_apgqnb
pets/Rottweiler.jpg -> media/pets/Rottweiler_p3oqjj
pets/Russian_Blue.jpg -> media/pets/Russian_Blue_pppker
pets/Scottish_Fold.jpg -> media/pets/Scottish_Fold_q6pvjz
pets/Shih_Tzu.jpg -> media/pets/Shih_Tzu_fjkhfh
pets/Siamese.jpg -> media/pets/Siamese_nrxuns
"""

MAP = {}
for line in RAW.strip().splitlines():
    old, new = [x.strip() for x in line.split("->")]
    MAP[old] = new

fixed = 0
for model in apps.get_models():
    file_fields = [f for f in model._meta.get_fields() if isinstance(f, models.FileField)]
    for f in file_fields:
        for obj in model.objects.all():
            value = getattr(obj, f.name)
            name = value.name if value else ""
            if name in MAP:
                model.objects.filter(pk=obj.pk).update(**{f.name: MAP[name]})
                fixed += 1
                print(model.__name__, obj.pk, name, "->", MAP[name])
            elif name:
                print("NO MATCH:", model.__name__, obj.pk, name)

print("done:", fixed)