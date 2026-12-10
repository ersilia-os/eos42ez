# Model checkpoints

The three folders hold the trained Chemprop ensembles of Wong et al., *Discovery of a structural
class of antibiotics with explainable deep learning*, Nature (2023),
[doi:10.1038/s41586-023-06887-8](https://doi.org/10.1038/s41586-023-06887-8). They are copied
unchanged from [felixjwong/antibioticsai](https://github.com/felixjwong/antibioticsai/tree/83403d483def9aa6a90df850b3d0454b3030cf47/final_checkpoints)
at commit `83403d483def9aa6a90df850b3d0454b3030cf47`, folder `final_checkpoints/`, under the authors' MIT licence.

| folder | output column | cell line | checkpoints |
|---|---|---|---|
| `cytotox_hepg2` | `cytotoxicity_hepg2` | HepG2 (liver carcinoma) | 20 |
| `cytotox_primary` | `cytotoxicity_hskmc` | HSkMC (primary skeletal muscle) | 20 |
| `cytotox_imr90` | `cytotoxicity_imr90` | IMR-90 (lung fibroblast) | 20 |

Each output is the mean of its folder's 20 models, as in the authors' release. Every checkpoint
records the training file it was fitted on (`data_path` in its saved arguments), and each folder's
20 models name the same file. Each model was trained on its own random 80/10/10 split of that
file (`seed` = model number).

| file | sha256 | data_path | seed |
|---|---|---|---|
| `cytotox_hepg2/model_1.pt` | `4433fd0c322d0a6f473dc0988beacbb393435da0366a0d630af4362ce4b4a739` | `final_tox_hepg2/hepg2_tox_full.csv` | 1 |
| `cytotox_hepg2/model_2.pt` | `cd2f467c4bfda7187e5b75017019790752b03e4daa7a340b44a8d21e4a5a3dca` | `final_tox_hepg2/hepg2_tox_full.csv` | 2 |
| `cytotox_hepg2/model_3.pt` | `594380b9c08efa856b64b7b934b8d42ae521dbda58728de5b3991a32d504cb52` | `final_tox_hepg2/hepg2_tox_full.csv` | 3 |
| `cytotox_hepg2/model_4.pt` | `938ea024e929caa5ca69dbf3bdd4b8e7b9404aaee86c89c570bb9fd280a44864` | `final_tox_hepg2/hepg2_tox_full.csv` | 4 |
| `cytotox_hepg2/model_5.pt` | `c8176d174b8cb3a13fb9e4c04fb791f3cf0fd3a614440002275a225ecdc38dfc` | `final_tox_hepg2/hepg2_tox_full.csv` | 5 |
| `cytotox_hepg2/model_6.pt` | `deef71803bff15f18089f776c867c09e56b73c05fe4e75ebdec5d541bd764308` | `final_tox_hepg2/hepg2_tox_full.csv` | 6 |
| `cytotox_hepg2/model_7.pt` | `22ceed47713209addddc4cadc0bd6717d30db5d45c857099aa7400dfa7712c1c` | `final_tox_hepg2/hepg2_tox_full.csv` | 7 |
| `cytotox_hepg2/model_8.pt` | `a62d411cfe48ff8012f1e9ab2d90cf05594c19439c43d4cd65b221ef131baddd` | `final_tox_hepg2/hepg2_tox_full.csv` | 8 |
| `cytotox_hepg2/model_9.pt` | `3278ad6a65ee34deeaae786b8b4fc8ce50a2af3465531993c11dc7e6cd5e3410` | `final_tox_hepg2/hepg2_tox_full.csv` | 9 |
| `cytotox_hepg2/model_10.pt` | `8e51b78d3230d6551ef4af685ee2814ba819d69c96db9b05c29d8bff93a99edb` | `final_tox_hepg2/hepg2_tox_full.csv` | 10 |
| `cytotox_hepg2/model_11.pt` | `076c91347a6feab871ed0a4bba2b32b8796ae915af2a0d52500fa379c20f052e` | `final_tox_hepg2/hepg2_tox_full.csv` | 11 |
| `cytotox_hepg2/model_12.pt` | `18f8a6abb86c9b1887cd1692b97da6620ec7db8882318e4ed1d5e0465c2035da` | `final_tox_hepg2/hepg2_tox_full.csv` | 12 |
| `cytotox_hepg2/model_13.pt` | `e8f6c76c3bd1c4a565b07f25f222399e00c57e915954584d570cb2e841ec926f` | `final_tox_hepg2/hepg2_tox_full.csv` | 13 |
| `cytotox_hepg2/model_14.pt` | `96705bfcb2b17794429c8ff809de91accb09ae85ba372ae5bbd08c4317163412` | `final_tox_hepg2/hepg2_tox_full.csv` | 14 |
| `cytotox_hepg2/model_15.pt` | `201ed1ccb593415e8b37bdf77e6cbab2289961c3eb4846c7c093645326d3e4c9` | `final_tox_hepg2/hepg2_tox_full.csv` | 15 |
| `cytotox_hepg2/model_16.pt` | `ac4aaaf9fec152cfe7de51b59e569c1474856e4632fe067ef787057417f48861` | `final_tox_hepg2/hepg2_tox_full.csv` | 16 |
| `cytotox_hepg2/model_17.pt` | `469e69e7f62da13542dfea30d20423c69befabe60f339fa3003bad8250a772e3` | `final_tox_hepg2/hepg2_tox_full.csv` | 17 |
| `cytotox_hepg2/model_18.pt` | `21b6844d5fa8a7bf3055c36e5ace3bc445302d6e949be9a1a463450d1cf7710c` | `final_tox_hepg2/hepg2_tox_full.csv` | 18 |
| `cytotox_hepg2/model_19.pt` | `0256bd26b8f2f9f95bcce02e012bb996fb866957920a1ea3ba0ca17207755b07` | `final_tox_hepg2/hepg2_tox_full.csv` | 19 |
| `cytotox_hepg2/model_20.pt` | `41bb8e6dc6d9025879338442b2fbe59428f93744e24ca95b93abefe6b02a7b71` | `final_tox_hepg2/hepg2_tox_full.csv` | 20 |
| `cytotox_primary/model_1.pt` | `15e8a1be65a64bb08b77f724d2797df98f6214a362818ae35aa10539192cea93` | `./primary_tox_full.csv` | 1 |
| `cytotox_primary/model_2.pt` | `bc2df6c344914642e5bcbfb287a3dc1f932c49940a1352df2ffae34649abfd0a` | `./primary_tox_full.csv` | 2 |
| `cytotox_primary/model_3.pt` | `bfa7d29b00d132ef919c347f24469620a5cc1b0bf09044740855518611a7fdd2` | `./primary_tox_full.csv` | 3 |
| `cytotox_primary/model_4.pt` | `5ee1c1782c1de7bc0e356eefd5c181c854a5839852e02f6983b033ae2b6e9cb4` | `./primary_tox_full.csv` | 4 |
| `cytotox_primary/model_5.pt` | `c3d09f2aeacbb7e1d1317efec913479981b4876a9284cc415d0d84004ecbf576` | `./primary_tox_full.csv` | 5 |
| `cytotox_primary/model_6.pt` | `165f034ec4ac74ddd6488ddc917421f6f5837aa8fb647571cbd01ca5159bdbe3` | `./primary_tox_full.csv` | 6 |
| `cytotox_primary/model_7.pt` | `5bcce7798b1989dfbddd6010c348de3161b7cd8d320d99007378e03f48e47952` | `./primary_tox_full.csv` | 7 |
| `cytotox_primary/model_8.pt` | `ed5602d3c53db6080014ce5c9b5d4ca30f4bebd4e072407fc4a75524c646f1f4` | `./primary_tox_full.csv` | 8 |
| `cytotox_primary/model_9.pt` | `4b41b13ca5c7eb30ef730cf71ecf2c95b68c922260d544b25daa0ab57c20999b` | `./primary_tox_full.csv` | 9 |
| `cytotox_primary/model_10.pt` | `9d7f3ca41200ce1f19e3f9f2ac8841cb16b5d55623a0b532c56666bc54c4014b` | `./primary_tox_full.csv` | 10 |
| `cytotox_primary/model_11.pt` | `3f2ebd5e1c60277d2f24a3a31ce677247186cf7cdc82e413ecdb10fa70856c1e` | `./primary_tox_full.csv` | 11 |
| `cytotox_primary/model_12.pt` | `e2c7ee20bcb7f5f18391862af3763a7571afa09559b8f30a5733364e928fa526` | `./primary_tox_full.csv` | 12 |
| `cytotox_primary/model_13.pt` | `aa5642aa1fa2fdbd7da30ac5b06084b7ec2d2f1cba4c67c7a9282fd80059e728` | `./primary_tox_full.csv` | 13 |
| `cytotox_primary/model_14.pt` | `7b68723e5f9288df39f8c00613e5cfdd51c6d496c1a025c10b10677e8e6915a2` | `./primary_tox_full.csv` | 14 |
| `cytotox_primary/model_15.pt` | `ebc866108f59b90988b40f79197b1b5694992e300cdc321007a87cf4cf36268f` | `./primary_tox_full.csv` | 15 |
| `cytotox_primary/model_16.pt` | `fd5c93f1cf4f9059a1d378f3639cc3f455223753dea43cb7efac5e795b760e7f` | `./primary_tox_full.csv` | 16 |
| `cytotox_primary/model_17.pt` | `d3fb86764377bc23cdd65b1cc24a05781e00782a72f5f98f1a93cdde78eb9396` | `./primary_tox_full.csv` | 17 |
| `cytotox_primary/model_18.pt` | `98104ff5020ad0365223543d0888fb9de2183ff0475b52ca0277d7c35a9c0b88` | `./primary_tox_full.csv` | 18 |
| `cytotox_primary/model_19.pt` | `c8208bb3ef54ae0af15c3af12fa4a448bc7933598ff74b4da3d795e5aaece430` | `./primary_tox_full.csv` | 19 |
| `cytotox_primary/model_20.pt` | `9f26b26642d62dd54045ed76132633022e57e1b9695dcaaa616364de6c50c214` | `./primary_tox_full.csv` | 20 |
| `cytotox_imr90/model_1.pt` | `d47ac2ade27713a42ac572a7cf408208b2503aa64cffaf7bf465442015165072` | `./imr_cytotox_train.csv` | 1 |
| `cytotox_imr90/model_2.pt` | `a33bcc4bdcaeed5d7ab4a896caf5c4b0341c0bb76be85d64d82b6ff4268024e6` | `./imr_cytotox_train.csv` | 2 |
| `cytotox_imr90/model_3.pt` | `93c87f04066dddaad821681c36606362b9a68fb1e2da3736144ccb56b31a2424` | `./imr_cytotox_train.csv` | 3 |
| `cytotox_imr90/model_4.pt` | `c43381614359545ccc53d5046ac0bc387440165b0b969e552a0d3a75c39b63bd` | `./imr_cytotox_train.csv` | 4 |
| `cytotox_imr90/model_5.pt` | `f19327621767deebd287e38b40d1a456ccf8d3e3d0fe64d1dbda253f9d7bb2c1` | `./imr_cytotox_train.csv` | 5 |
| `cytotox_imr90/model_6.pt` | `ecd69a5e296501a74c12aa17310662dfdb0b2c6e27511cf2216df18abb07895a` | `./imr_cytotox_train.csv` | 6 |
| `cytotox_imr90/model_7.pt` | `30f73de0571125d3e4d7422563afa03cb74c190961b6171d53684dad3b37fd5e` | `./imr_cytotox_train.csv` | 7 |
| `cytotox_imr90/model_8.pt` | `3e0b5c526ad3a697873b24c37783603ec8d051ad8332d2d5cf6a6791e411391d` | `./imr_cytotox_train.csv` | 8 |
| `cytotox_imr90/model_9.pt` | `ece39de5bc2fee51835d4a8ed309574e851878d90114b13b8431ad9ad45fbc87` | `./imr_cytotox_train.csv` | 9 |
| `cytotox_imr90/model_10.pt` | `dff73321bc38141c4d8675a4a23ee6dad14468df462a84802b3ec2e1d137b5d5` | `./imr_cytotox_train.csv` | 10 |
| `cytotox_imr90/model_11.pt` | `0bd6d66874e7ed9fc15f4f72a844a889e060b97397f6cd02f10ae8e84f6c9b4e` | `./imr_cytotox_train.csv` | 11 |
| `cytotox_imr90/model_12.pt` | `0581d408562fb22281518ced0f17b4835826a245225afd2e7547eefd82c5ffa8` | `./imr_cytotox_train.csv` | 12 |
| `cytotox_imr90/model_13.pt` | `4f1f3fb3b2ec7ae34423dac2040238127faeeec305a8b940cfe24e5c5a3fa083` | `./imr_cytotox_train.csv` | 13 |
| `cytotox_imr90/model_14.pt` | `36ddde78f3a4dcc585b75c37a80fb9bd4fa5e3091fb99f339ef76080c0f32c69` | `./imr_cytotox_train.csv` | 14 |
| `cytotox_imr90/model_15.pt` | `56c06eca6b4cdde13efc8aaa73a175d28bad7d054ba70debc270ce9ac0e158a1` | `./imr_cytotox_train.csv` | 15 |
| `cytotox_imr90/model_16.pt` | `116a09f5e5345b0835d7905214714461fee8ad4c24118f5c39f5dc636bfb94ab` | `./imr_cytotox_train.csv` | 16 |
| `cytotox_imr90/model_17.pt` | `90569e51ee7934808cee70681e2f7188daa821ed77c3ee70de834bfddc753aaf` | `./imr_cytotox_train.csv` | 17 |
| `cytotox_imr90/model_18.pt` | `7c4a7fc97dfc641661e7928efc5dbf1b94a6ef8feb95046e03d9368325a131a5` | `./imr_cytotox_train.csv` | 18 |
| `cytotox_imr90/model_19.pt` | `43f50fc5fb5650976dce39cf4a7d59d4136fd592df3426d8d819e72ca7ef1493` | `./imr_cytotox_train.csv` | 19 |
| `cytotox_imr90/model_20.pt` | `a70d7adaafd922ce671429a1aa6f1a197c365599bf9ffde1b9d7f63518ef342d` | `./imr_cytotox_train.csv` | 20 |
