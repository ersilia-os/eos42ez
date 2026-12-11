import os
import csv
import sys

import chemprop
import chemprop.features.featurization as featurization
from chemprop.train.make_predictions import load_model
from rdkit import Chem, RDLogger

# The three ensembles featurise the input identically (rdkit_2d_normalized descriptors, no
# feature scaling, default atom and bond settings), so the molecules and descriptors are
# computed once and reused instead of once per ensemble. make_predictions() reads them through
# load_data(); wrapping that function leaves the vendored chemprop unchanged. The cache key
# includes every setting that affects featurisation, so data is only reused when they match.
# make_predictions() replaces the module-level PARAMS object (set_features() calls
# reset_featurization_parameters()) before it calls load_data(), so the key reads it at call time.
_make_predictions_module = sys.modules["chemprop.train.make_predictions"]
_load_data = _make_predictions_module.load_data
_data_cache = {}


def _load_data_once(args, smiles):
    params = featurization.PARAMS
    key = (
        tuple(s[0] for s in smiles),
        tuple(args.features_generator or ()),
        args.no_features_scaling,
        params.EXPLICIT_H,
        params.ADDING_H,
        params.REACTION,
        params.REACTION_MODE,
        params.KEEP_ATOM_MAP,
        params.EXTRA_ATOM_FDIM,
        params.EXTRA_BOND_FDIM,
    )
    if key not in _data_cache:
        _data_cache[key] = _load_data(args, smiles)
    return _data_cache[key]


_make_predictions_module.load_data = _load_data_once

# parse arguments
input_file = sys.argv[1]
output_file = sys.argv[2]

# current file directory
root = os.path.dirname(os.path.abspath(__file__))
checkpoints = os.path.abspath(os.path.join(root, "..", "..", "checkpoints"))

# one checkpoint directory per cytotoxicity endpoint, in output column order
MODELS = [
    os.path.join(checkpoints, "cytotox_hepg2"),
    os.path.join(checkpoints, "cytotox_primary"),
    os.path.join(checkpoints, "cytotox_imr90"),
]


def predict(checkpoint_dir, smiles_list):
    """Predict for every molecule with one ensemble, loading it only once.

    The ensemble is loaded up front with load_model() and handed to
    make_predictions() as model_objects, so its 20 checkpoints are read once for
    the whole batch instead of once per molecule.
    """
    arguments = [
        "--test_path", "/dev/null",
        "--preds_path", "/dev/null",
        "--checkpoint_dir", checkpoint_dir,
        "--features_generator", "rdkit_2d_normalized",
        "--no_features_scaling",
        "--num_workers", "0",
    ]
    args = chemprop.args.PredictArgs().parse_args(arguments)
    model_objects = load_model(args, generator=False)
    preds = chemprop.train.make_predictions(
        args=args,
        smiles=[[smiles] for smiles in smiles_list],
        model_objects=model_objects,
    )
    return preds


def has_heavy_atoms(smiles):
    """Return True if the SMILES parses to a molecule with at least one heavy atom.

    RDKit reads an empty SMILES as a molecule with no atoms, and chemprop's prediction step only
    rejects SMILES that fail to parse, so such inputs would otherwise get predictions. This is
    the test chemprop applies to its training data (filter_invalid_smiles). RDKit logging is
    switched off here because chemprop has already reported each SMILES that fails to parse.
    """
    RDLogger.DisableLog("rdApp.*")
    try:
        mol = Chem.MolFromSmiles(smiles)
    finally:
        RDLogger.EnableLog("rdApp.*")
    return mol is not None and mol.GetNumHeavyAtoms() > 0


def as_float_string(prediction):
    """Return the prediction as a string, or "" if it is not a number.

    Invalid SMILES come back from chemprop as the string "Invalid SMILES".
    """
    try:
        return str(float(prediction[0]))
    except (TypeError, ValueError, IndexError):
        return ""


# Read SMILES from .csv file
with open(input_file, "r") as f:
    reader = csv.reader(f)
    next(reader)  # skip header
    smiles_list = [r[0] if r else "" for r in reader]  # a blank line is an empty input

# Run each ensemble over the whole batch, freeing it before loading the next one. An error in
# an ensemble stops the run instead of leaving its column silently empty.
columns = []
for checkpoint_dir in MODELS:
    if smiles_list:
        column = [as_float_string(p) for p in predict(checkpoint_dir, smiles_list)]
    else:
        column = []
    column += [""] * (len(smiles_list) - len(column))  # never write a short column
    columns.append(column)

with open(output_file, "w") as f:
    writer = csv.writer(f, lineterminator="\n")
    writer.writerow(["cytotoxicity_hepg2", "cytotoxicity_hskmc", "cytotoxicity_imr90"])  # header with column names
    for i, smiles in enumerate(smiles_list):
        if has_heavy_atoms(smiles):
            writer.writerow([column[i] for column in columns])
        else:
            writer.writerow([""] * len(columns))
