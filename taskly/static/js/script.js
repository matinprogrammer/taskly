function addFormSet(prefix, areaId, btnId, templateId) {
    const formsetArea = document.getElementById(areaId).querySelector(".formset-content");
    const addBtn = document.getElementById(btnId);
    const emptyFormTemplate = document.getElementById(templateId).innerHTML;

    addBtn.addEventListener("click", function () {
        const totalFormsInput = document.querySelector(`#id_${prefix}-TOTAL_FORMS`);
        const formIndex = parseInt(totalFormsInput.value);

        const newFormHtml = emptyFormTemplate.replace(/__prefix__/g, formIndex);

        formsetArea.insertAdjacentHTML("beforeend", newFormHtml);
        totalFormsInput.value = formIndex + 1;

        const newForm = formsetArea.lastElementChild;
        const deleteBtn = newForm.querySelector(".delete-btn");

        if (deleteBtn) {
            attachDeleteHandlerOnFormSet(deleteBtn, newForm);
        }
        initDatePickers(newForm);
    });
}

function attachDeleteHandlerOnFormSet(deleteBtn, formRow) {
    const deleteCheckbox = formRow.querySelector(`input[type="checkbox"][name$="-DELETE"]`);

    deleteBtn.addEventListener("click", function () {
        formRow.style.display = "none";

        if (deleteCheckbox) {
            deleteCheckbox.checked = true;
        }
    });
}

function add_selectize_block(selectize_block) {
    $(`#${selectize_block}`).selectize({
        plugins: ['remove_button'],
        delimiter: ',',
        persist: false,
        create: false,
        maxItems: null,
        onChange: function (values) {
            $(`#${selectize_block}`).val(values);
        }
    });
}

function initDatePickers(context) {
    $(context).find(".datetimepicker").each(function () {
        const id = $(this).attr("id");
        $(`#${id}`).MdPersianDateTimePicker({
            targetTextSelector: `#${id}`,
            englishNumber: true,
            enableTimePicker: true,
            stepping: 5,
            textFormat: 'yyyy-MM-dd HH:MM',
            dateFormat: 'yyyy-MM-dd HH:MM',
        });
    });

}

$(document).ready(function () {
    $(document).find(".delete-btn").each(function () {
        attachDeleteHandlerOnFormSet($(this)[0], $(this).parent()[0]);
    });
});
$(document).ready(function () {
    initDatePickers(document);
});
